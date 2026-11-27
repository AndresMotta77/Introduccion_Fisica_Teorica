"""
pigs.py -- path-integral ground-state (projection) Monte Carlo with the
Kole-De Raedt slice weight, for hydrogen (and the oscillator as a control).

Sampled weight (open path, M slices, beads x_0 ... x_M in R^3):
    Pi(x_0..x_M) prop. to Psi_T(x_0) prod_{k=0}^{M-1} rho0(x_k,x_{k+1};dtau) e^{-I(x_k,x_{k+1})} Psi_T(x_M)
with I the bridge-averaged slice action of slice_weight.py. Total projection time
T = M dtau. Atomic units, D = 1/2, so a free step has variance dtau per component.

Moves (all exact for the free part, Metropolis on the rest):
  * interior staging: pick a segment of l slices with fixed end beads, redraw the
    l-1 interior beads from the free Brownian bridge (Levy construction), accept
    with min(1, exp(-(I_new - I_old))) summed over the l slices;
  * end moves: redraw beads 0..l-1 (or M-l+1..M) as a free random walk from the
    fixed bead l (or M-l), accept with min(1, exp(-dI) Psi_T(new end)/Psi_T(old end)).
Both satisfy detailed balance with respect to Pi because the proposal density is
the free part of Pi restricted to the moved beads.

Estimators (P003 protocol):
  E_mix   = <E_L(x_0) + E_L(x_M)>/2, E_L = (H Psi_T)/Psi_T          mixed
  r_end   = <|x_0| + |x_M|>/2                                       mixed (shown, not used as <r>)
  r_mid, invr_mid, r2_mid, histogram of |x_{M/2}|                   pure (middle bead)
Each chain has its own xoshiro256+ generator seeded by splitmix64(seed + chain),
so results do not depend on thread scheduling.

Library versions: python 3.13, numpy 2.5.3, numba 0.68.1
"""
import math
import numpy as np
from numba import njit, prange
from slice_weight import (slice_action, slice_action_primitive, gl_rule,
                          POT_COULOMB, POT_HARMONIC)

POT_PRIMITIVE = 2
TRIAL_EXP = 0        # Psi_T = exp(-alpha r)            (hydrogen)
TRIAL_GAUSS = 1      # Psi_T = exp(-alpha r^2 / 2)      (oscillator)


# ------------------------------------------------------------------ RNG
@njit(cache=True)
def _splitmix(x):
    x = (x + np.uint64(0x9E3779B97F4A7C15)) & np.uint64(0xFFFFFFFFFFFFFFFF)
    z = x
    z = ((z ^ (z >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)) & np.uint64(0xFFFFFFFFFFFFFFFF)
    z = ((z ^ (z >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)) & np.uint64(0xFFFFFFFFFFFFFFFF)
    return x, z ^ (z >> np.uint64(31))


@njit(cache=True)
def seed_state(seed):
    s = np.empty(4, np.uint64)
    x = np.uint64(seed)
    for i in range(4):
        x, z = _splitmix(x)
        s[i] = z
    return s


@njit(cache=True)
def _rotl(x, k):
    return (x << np.uint64(k)) | (x >> np.uint64(64 - k))


@njit(cache=True)
def rand_u(s):
    """Uniform in [0, 1) (xoshiro256+)."""
    res = s[0] + s[3]
    t = s[1] << np.uint64(17)
    s[2] ^= s[0]
    s[3] ^= s[1]
    s[1] ^= s[2]
    s[0] ^= s[3]
    s[2] ^= t
    s[3] = _rotl(s[3], 45)
    return float(res >> np.uint64(11)) * (1.0/9007199254740992.0)


@njit(cache=True)
def rand_n(s):
    """Standard normal (Box-Muller, one value per call)."""
    u1 = 1.0 - rand_u(s)          # (0, 1]
    u2 = rand_u(s)
    return math.sqrt(-2.0*math.log(u1))*math.cos(2.0*math.pi*u2)


# ------------------------------------------------------------------ physics
@njit(cache=True)
def action(x, i, j, dtau, gx, gw, pot, eta):
    if pot == POT_PRIMITIVE:
        return slice_action_primitive(x[i, 0], x[i, 1], x[i, 2], x[j, 0], x[j, 1], x[j, 2], dtau, eta)
    return slice_action(x[i, 0], x[i, 1], x[i, 2], x[j, 0], x[j, 1], x[j, 2], dtau, gx, gw, pot)


@njit(cache=True)
def log_trial(r, trial, alpha):
    if trial == TRIAL_EXP:
        return -alpha*r
    return -0.5*alpha*r*r


@njit(cache=True)
def local_energy(r, trial, alpha, pot):
    if trial == TRIAL_EXP:          # hydrogen, -1/2 lap - 1/r
        return -0.5*alpha*alpha + (alpha - 1.0)/r
    return 1.5*alpha + 0.5*(1.0 - alpha*alpha)*r*r     # oscillator, -1/2 lap + r^2/2


@njit(cache=True)
def _norm(x, k):
    return math.sqrt(x[k, 0]*x[k, 0] + x[k, 1]*x[k, 1] + x[k, 2]*x[k, 2])


# ------------------------------------------------------------------ one chain
@njit(cache=True)
def run_chain(seed, M, dtau, pot, eta, trial, alpha, lseg, nwarm, nblocks, bsize,
              gx, gw, hist_dr, nbins, x_init):
    s = seed_state(seed)
    x = x_init.copy()
    I = np.empty(M)
    for k in range(M):
        I[k] = action(x, k, k + 1, dtau, gx, gw, pot, eta)
    y = np.empty((lseg + 1, 3))
    Inew = np.empty(lseg)
    sq = math.sqrt(dtau)
    mid = M//2
    nint = max(1, (2*M)//lseg)
    # outputs: per block means of E_mix, r_end, r_mid, invr_mid, r2_mid
    out = np.zeros((nblocks, 5))
    hist = np.zeros(nbins + 1)
    acc = np.zeros(4)      # interior accepted, interior tried, end accepted, end tried
    nsweeps = nwarm + nblocks*bsize
    for sweep in range(nsweeps):
        # --- interior staging moves
        if M >= 2:
            l = min(lseg, M)
            for _ in range(nint):
                j = int(rand_u(s)*(M - l + 1))
                for c in range(3):
                    y[0, c] = x[j, c]
                    y[l, c] = x[j + l, c]
                for i in range(1, l):
                    rem = l - i + 1
                    var = dtau*(rem - 1)/rem
                    sd = math.sqrt(var)
                    for c in range(3):
                        y[i, c] = y[i - 1, c] + (y[l, c] - y[i - 1, c])/rem + sd*rand_n(s)
                dS = 0.0
                for i in range(l):
                    Inew[i] = action(y, i, i + 1, dtau, gx, gw, pot, eta)
                    dS += Inew[i] - I[j + i]
                acc[1] += 1
                if dS <= 0.0 or rand_u(s) < math.exp(-dS):
                    acc[0] += 1
                    for i in range(1, l):
                        for c in range(3):
                            x[j + i, c] = y[i, c]
                    for i in range(l):
                        I[j + i] = Inew[i]
        # --- end moves (left, then right), twice each
        l = min(lseg, M)
        for rep in range(4):
            left = (rep % 2 == 0)
            if left:
                for c in range(3):
                    y[l, c] = x[l, c]
                for i in range(l - 1, -1, -1):
                    for c in range(3):
                        y[i, c] = y[i + 1, c] + sq*rand_n(s)
                dS = 0.0
                for i in range(l):
                    Inew[i] = action(y, i, i + 1, dtau, gx, gw, pot, eta)
                    dS += Inew[i] - I[i]
                rn = math.sqrt(y[0, 0]**2 + y[0, 1]**2 + y[0, 2]**2)
                ro = _norm(x, 0)
            else:
                # y[0] = x[M-l] fixed, y[l] = new end x[M]
                for c in range(3):
                    y[0, c] = x[M - l, c]
                for i in range(1, l + 1):
                    for c in range(3):
                        y[i, c] = y[i - 1, c] + sq*rand_n(s)
                dS = 0.0
                for i in range(l):
                    Inew[i] = action(y, i, i + 1, dtau, gx, gw, pot, eta)
                    dS += Inew[i] - I[M - l + i]
                rn = math.sqrt(y[l, 0]**2 + y[l, 1]**2 + y[l, 2]**2)
                ro = _norm(x, M)
            dlog = log_trial(rn, trial, alpha) - log_trial(ro, trial, alpha) - dS
            acc[3] += 1
            if dlog >= 0.0 or rand_u(s) < math.exp(dlog):
                acc[2] += 1
                if left:
                    for i in range(l):
                        for c in range(3):
                            x[i, c] = y[i, c]
                        I[i] = Inew[i]
                else:
                    for i in range(1, l + 1):
                        for c in range(3):
                            x[M - l + i, c] = y[i, c]
                    for i in range(l):
                        I[M - l + i] = Inew[i]
        # --- measure
        if sweep >= nwarm:
            b = (sweep - nwarm)//bsize
            r0 = _norm(x, 0); rM = _norm(x, M); rm = _norm(x, mid)
            out[b, 0] += 0.5*(local_energy(r0, trial, alpha, pot) + local_energy(rM, trial, alpha, pot))
            out[b, 1] += 0.5*(r0 + rM)
            out[b, 2] += rm
            out[b, 3] += 1.0/rm
            out[b, 4] += rm*rm
            ib = int(rm/hist_dr)
            if ib > nbins:
                ib = nbins
            hist[ib] += 1.0
    out /= bsize
    return out, hist, acc, x


@njit(parallel=True, cache=True)
def run_chains(seeds, M, dtau, pot, eta, trial, alpha, lseg, nwarm, nblocks, bsize,
               gx, gw, hist_dr, nbins, x_inits):
    nc = seeds.shape[0]
    outs = np.zeros((nc, nblocks, 5))
    hists = np.zeros((nc, nbins + 1))
    accs = np.zeros((nc, 4))
    xs = np.zeros_like(x_inits)
    for c in prange(nc):
        o, hh, a, xf = run_chain(seeds[c], M, dtau, pot, eta, trial, alpha, lseg, nwarm,
                                 nblocks, bsize, gx, gw, hist_dr, nbins, x_inits[c])
        outs[c] = o
        hists[c] = hh
        accs[c] = a
        xs[c] = xf
    return outs, hists, accs, xs


def initial_paths(nchains, M, dtau, rng, r0=1.0):
    """Start each chain as a free random walk around a point at distance ~r0."""
    x = np.zeros((nchains, M + 1, 3))
    for c in range(nchains):
        start = rng.normal(size=3)
        start *= r0/np.linalg.norm(start)
        steps = 0.3*np.sqrt(dtau)*rng.normal(size=(M, 3))
        x[c, 0] = start
        x[c, 1:] = start + np.cumsum(steps, axis=0)
        # pull the walk back towards the start so the path stays near the nucleus
        x[c] -= np.linspace(0, 1, M + 1)[:, None]*(x[c, -1] - start)[None, :]
    return x


def simulate(dtau, T, alpha, pot=POT_COULOMB, trial=TRIAL_EXP, eta=0.0, nchains=64,
             nwarm=500, nblocks=100, bsize=50, lseg_time=0.5, nquad=16, seed=1,
             hist_dr=0.25, rmax=10.0):
    M = int(round(T/dtau))
    if M % 2:
        M += 1
    lseg = max(2, int(round(lseg_time/dtau)))
    gx, gw = gl_rule(nquad)
    rng = np.random.default_rng(seed)
    x0 = initial_paths(nchains, M, dtau, rng)
    seeds = np.array([seed*100003 + c for c in range(nchains)], dtype=np.uint64)
    nbins = int(round(rmax/hist_dr))
    outs, hists, accs, xs = run_chains(seeds, M, dtau, pot, eta, trial, alpha, lseg, nwarm,
                                       nblocks, bsize, gx, gw, hist_dr, nbins, x0)
    return dict(M=M, lseg=lseg, outs=outs, hists=hists, accs=accs, xs=xs,
                params=dict(dtau=dtau, T=T, alpha=alpha, pot=pot, trial=trial, eta=eta,
                            nchains=nchains, nwarm=nwarm, nblocks=nblocks, bsize=bsize,
                            lseg=lseg, nquad=nquad, seed=seed, hist_dr=hist_dr, rmax=rmax))


# ------------------------------------------------------------------ statistics
def chain_stats(outs, q):
    """Mean and standard error of quantity q from independent chains.
    Each chain's mean is one independent sample (chains are independent and long);
    the error is the standard deviation of chain means / sqrt(nchains).
    Also returns tau_int estimated from blocking within chains (blocks of bsize sweeps
    doubled until the error estimate plateaus), for reporting."""
    cm = outs[:, :, q].mean(axis=1)
    n = len(cm)
    return cm.mean(), cm.std(ddof=1)/np.sqrt(n)


def blocking_curve(outs, q):
    """Standard error of the grand mean from blocking the pooled block series
    (each chain blocked separately, then combined), for block lengths 1, 2, 4, ...
    in units of the stored blocks."""
    data = outs[:, :, q]
    nc, nb = data.shape
    res = []
    L = 1
    while nb//L >= 8:
        k = nb//L
        bl = data[:, :k*L].reshape(nc, k, L).mean(axis=2)
        var = bl.var(ddof=1)            # pooled over chains and blocks
        res.append((L, np.sqrt(var/(nc*k))))
        L *= 2
    return res
