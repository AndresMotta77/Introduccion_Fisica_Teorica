"""
Path-integral ground-state (PIGS) Monte Carlo for hydrogen with the Kole-De Raedt action.

What is sampled
---------------
Open paths x_0, ..., x_M in R^3 (M slices of length dtau, projection time T = M dtau)
with probability density proportional to

    Psi_T(x_0) prod_{k=0}^{M-1} w(x_k, x_{k+1}) Psi_T(x_M),    w = rho0 exp(-I).

For the Kole-De Raedt weight this is a normalisable probability density (article,
Sec. 3): 0 < w <= rho0 exp(sqrt(2 pi dtau)), so the integral is finite.

What is measured, once per sweep after the warm-up
--------------------------------------------------
    E_mix    = (E_L(x_0) + E_L(x_M)) / 2       mixed energy estimator
    r_end    = (|x_0| + |x_M|) / 2             mixed estimator; not <r>
    r_mid, 1/r_mid, r_mid^2 at x_{M/2}         pure estimators (middle bead)
    histogram of |x_{M/2}|                     radial probability per bin; the
                                               measure 4 pi r^2 dr is in the counts
Measurements are averaged in blocks of `block_size` sweeps.

One sweep
---------
    2M/seg staging moves at random positions, then four end moves (left, right,
    left, right), where seg = segment_time/dtau slices (at least 2).

Statistics
----------
Chains are independent (own seed, own starting path), so the error of any average
is the standard deviation of the chain means over sqrt(n_chains)
(RunResult.estimate). statistics.py has the blocking check and the fits.
"""
import json
import math
from dataclasses import dataclass, asdict, field

import numpy as np
from numba import njit, prange

from .constants import (POT_COULOMB, TRIAL_EXP, N_OBS, OBSERVABLE_NAMES, OBS_E_MIX, OBS_R_END,
                        OBS_R_MID, OBS_INV_R_MID, OBS_R2_MID)
from .rng import seed_state
from .slice_action import slice_action_between, gauss_legendre
from .moves import staging_move, end_move, _norm
from .trial import local_energy
from .paths import initial_paths


# ====================================================================== one chain
@njit(cache=True)
def run_chain(seed, n_slices, dtau, potential, eta, trial, alpha, seg, n_warmup, n_blocks,
              block_size, gl_nodes, gl_weights, hist_bin_width, n_hist_bins, start_path):
    """Run one Markov chain. Returns (block_means, histogram, acceptance, final_path).

    block_means : (n_blocks, N_OBS) block averages of the observables (constants.OBS_*)
    histogram   : (n_hist_bins + 1,) counts of |x_{M/2}|; the last bin is the overflow
    acceptance  : [staging accepted, staging tried, end accepted, end tried]
    """
    state = seed_state(seed)
    path = start_path.copy()
    actions = np.empty(n_slices)                      # actions[k] = I(x_k, x_{k+1})
    for k in range(n_slices):
        actions[k] = slice_action_between(path, k, k + 1, dtau, potential, eta, gl_nodes, gl_weights)
    trial_path = np.empty((seg + 1, 3))
    trial_actions = np.empty(seg)
    sqrt_dtau = math.sqrt(dtau)
    middle = n_slices//2
    n_staging = max(1, (2*n_slices)//seg)

    block_means = np.zeros((n_blocks, N_OBS))
    histogram = np.zeros(n_hist_bins + 1)
    acceptance = np.zeros(4)
    n_sweeps = n_warmup + n_blocks*block_size

    for sweep in range(n_sweeps):
        # ---- interior staging moves
        if n_slices >= 2:
            s = min(seg, n_slices)
            for _ in range(n_staging):
                acceptance[1] += 1
                if staging_move(path, actions, n_slices, s, dtau, potential, eta, gl_nodes,
                                gl_weights, state, trial_path, trial_actions):
                    acceptance[0] += 1
        # ---- end moves: left, right, left, right
        s = min(seg, n_slices)
        for rep in range(4):
            acceptance[3] += 1
            if end_move(path, actions, n_slices, s, rep % 2 == 0, dtau, sqrt_dtau, potential, eta,
                        trial, alpha, gl_nodes, gl_weights, state, trial_path, trial_actions):
                acceptance[2] += 1
        # ---- measurements
        if sweep >= n_warmup:
            b = (sweep - n_warmup)//block_size
            r_first = _norm(path, 0)
            r_last = _norm(path, n_slices)
            r_mid = _norm(path, middle)
            block_means[b, OBS_E_MIX] += 0.5*(local_energy(r_first, trial, alpha, potential)
                                             + local_energy(r_last, trial, alpha, potential))
            block_means[b, OBS_R_END] += 0.5*(r_first + r_last)
            block_means[b, OBS_R_MID] += r_mid
            block_means[b, OBS_INV_R_MID] += 1.0/r_mid
            block_means[b, OBS_R2_MID] += r_mid*r_mid
            k = int(r_mid/hist_bin_width)
            if k > n_hist_bins:
                k = n_hist_bins
            histogram[k] += 1.0
    block_means /= block_size
    return block_means, histogram, acceptance, path


@njit(parallel=True, cache=True)
def run_chains(seeds, n_slices, dtau, potential, eta, trial, alpha, seg, n_warmup, n_blocks,
               block_size, gl_nodes, gl_weights, hist_bin_width, n_hist_bins, start_paths):
    """Run independent chains in parallel (one seed and one start path per chain)."""
    n_chains = seeds.shape[0]
    block_means = np.zeros((n_chains, n_blocks, N_OBS))
    histograms = np.zeros((n_chains, n_hist_bins + 1))
    acceptance = np.zeros((n_chains, 4))
    final_paths = np.zeros_like(start_paths)
    for c in prange(n_chains):
        bm, hist, acc, path = run_chain(seeds[c], n_slices, dtau, potential, eta, trial, alpha, seg,
                                        n_warmup, n_blocks, block_size, gl_nodes, gl_weights,
                                        hist_bin_width, n_hist_bins, start_paths[c])
        block_means[c] = bm
        histograms[c] = hist
        acceptance[c] = acc
        final_paths[c] = path
    return block_means, histograms, acceptance, final_paths


# ====================================================================== Python interface
@dataclass
class RunConfig:
    """Everything that defines a run. Field names follow the article's notation.

    dtau          time step (hartree^-1)
    T             projection time; M = T/dtau slices, rounded up to an even number
    alpha         trial-function parameter (exp(-alpha r) or exp(-alpha r^2/2))
    potential     constants.POT_*            trial    constants.TRIAL_*
    eta           cutoff radius of the primitive control (ignored otherwise)
    n_chains, n_warmup, n_blocks, block_size   chains and sweeps
    segment_time  imaginary time covered by one move (1.0 for energies, 4.0 for radial runs)
    n_quad        Gauss-Legendre nodes per panel in the slice action
    seed          master seed; chain c uses seed*100003 + c
    hist_bin_width, r_max   radial histogram of the middle bead (plus one overflow bin)
    """
    dtau: float
    T: float
    alpha: float
    potential: int = POT_COULOMB
    trial: int = TRIAL_EXP
    eta: float = 0.0
    n_chains: int = 64
    n_warmup: int = 500
    n_blocks: int = 100
    block_size: int = 50
    segment_time: float = 0.5
    n_quad: int = 16
    seed: int = 1
    hist_bin_width: float = 0.25
    r_max: float = 10.0

    @property
    def n_slices(self) -> int:
        M = int(round(self.T/self.dtau))
        return M + 1 if M % 2 else M                  # even, so x_{M/2} is a bead

    @property
    def segment_slices(self) -> int:
        return max(2, int(round(self.segment_time/self.dtau)))

    @property
    def n_hist_bins(self) -> int:
        return int(round(self.r_max/self.hist_bin_width))

    def chain_seeds(self) -> np.ndarray:
        return np.array([self.seed*100003 + c for c in range(self.n_chains)], dtype=np.uint64)


@dataclass
class RunResult:
    config: RunConfig
    block_means: np.ndarray       # (n_chains, n_blocks, N_OBS)
    histograms: np.ndarray        # (n_chains, n_hist_bins + 1)
    acceptance: np.ndarray        # (n_chains, 4)
    final_paths: np.ndarray       # (n_chains, M + 1, 3)
    elapsed: float = field(default=0.0)

    def chain_means(self, observable: int) -> np.ndarray:
        return self.block_means[:, :, observable].mean(axis=1)

    def estimate(self, observable: int):
        """(mean, standard error) of an observable from the independent chain means."""
        cm = self.chain_means(observable)
        return cm.mean(), cm.std(ddof=1)/np.sqrt(len(cm))

    def acceptance_rates(self):
        a = self.acceptance.sum(axis=0)
        return a[0]/max(a[1], 1), a[2]/max(a[3], 1)

    def summary(self) -> str:
        acc_s, acc_e = self.acceptance_rates()
        lines = [f"dtau={self.config.dtau} M={self.config.n_slices} seg={self.config.segment_slices} "
                 f"chains={self.config.n_chains} acceptance staging={acc_s:.2f} end={acc_e:.2f}"]
        for k, name in enumerate(OBSERVABLE_NAMES):
            m, e = self.estimate(k)
            lines.append(f"  {name:<9} {m:.6f} +- {e:.1e}")
        return "\n".join(lines)

    # same file format as the original code (results/raw/*.npz)
    def save(self, path: str):
        params = dict(dtau=self.config.dtau, T=self.config.T, alpha=self.config.alpha,
                      pot=self.config.potential, trial=self.config.trial, eta=self.config.eta,
                      nchains=self.config.n_chains, nwarm=self.config.n_warmup,
                      nblocks=self.config.n_blocks, bsize=self.config.block_size,
                      lseg=self.config.segment_slices, nquad=self.config.n_quad,
                      seed=self.config.seed, hist_dr=self.config.hist_bin_width,
                      rmax=self.config.r_max)
        np.savez_compressed(path, outs=self.block_means, hists=self.histograms,
                            accs=self.acceptance, M=self.config.n_slices,
                            lseg=self.config.segment_slices, elapsed=self.elapsed,
                            params=json.dumps(params))


def load_result(path: str) -> RunResult:
    """Read a run saved by RunResult.save or by the original code/run_all.py."""
    d = np.load(path, allow_pickle=False)
    p = json.loads(str(d["params"]))
    cfg = RunConfig(dtau=p["dtau"], T=p["T"], alpha=p["alpha"], potential=p["pot"],
                    trial=p["trial"], eta=p["eta"], n_chains=p["nchains"], n_warmup=p["nwarm"],
                    n_blocks=p["nblocks"], block_size=p["bsize"],
                    segment_time=p["lseg"]*p["dtau"], n_quad=p["nquad"], seed=p["seed"],
                    hist_bin_width=p["hist_dr"], r_max=p["rmax"])
    return RunResult(cfg, d["outs"], d["hists"], d["accs"], np.empty(0), float(d["elapsed"]))


def simulate(config: RunConfig) -> RunResult:
    """Run the chains of one configuration and return the result."""
    import time
    gl_nodes, gl_weights = gauss_legendre(config.n_quad)
    rng = np.random.default_rng(config.seed)
    start = initial_paths(config.n_chains, config.n_slices, config.dtau, rng)
    t0 = time.time()
    bm, hist, acc, paths = run_chains(config.chain_seeds(), config.n_slices, config.dtau,
                                      config.potential, config.eta, config.trial, config.alpha,
                                      config.segment_slices, config.n_warmup, config.n_blocks,
                                      config.block_size, gl_nodes, gl_weights,
                                      config.hist_bin_width, config.n_hist_bins, start)
    return RunResult(config, bm, hist, acc, paths, time.time() - t0)
