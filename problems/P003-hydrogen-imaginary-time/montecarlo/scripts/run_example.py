"""
run_example.py -- one hydrogen run, compared with its exact finite-dtau prediction.

    python scripts/run_example.py            (about a minute on two cores)

Prints the Monte Carlo averages, the deterministic prediction for the same dtau, T
and trial function, the difference in standard errors, and the exact 1s values.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from hydrogen_pigs import RunConfig, simulate, OBSERVABLE_NAMES          # noqa: E402
from hydrogen_pigs.reference.transfer import hydrogen_predictions        # noqa: E402
from hydrogen_pigs.statistics import histogram_chi2, blocking_curve      # noqa: E402

EXACT = {"E_mix": -0.5, "r_mid": 1.5, "invr_mid": 1.0, "r2_mid": 3.0}

config = RunConfig(dtau=0.25, T=16.0, alpha=0.8, n_chains=32, n_warmup=500, n_blocks=60,
                   block_size=50, segment_time=1.0, seed=7)
print(f"Running: dtau = {config.dtau}, T = {config.T} (M = {config.n_slices}), "
      f"Psi_T = exp(-{config.alpha} r), {config.n_chains} chains x "
      f"{config.n_blocks*config.block_size} measured sweeps")
result = simulate(config)
print(f"done in {result.elapsed:.0f} s; acceptance staging/end = "
      + "/".join(f"{a:.2f}" for a in result.acceptance_rates()))

print("Computing the exact expectation values of the same finite-dtau object ...")
pred = hydrogen_predictions(config.dtau, config.T, config.alpha)

print(f"\n{'observable':<10}{'Monte Carlo':>22}{'prediction':>14}{'z':>7}{'exact 1s':>10}")
for k, name in enumerate(OBSERVABLE_NAMES):
    m, e = result.estimate(k)
    ex = EXACT.get(name, "")
    print(f"{name:<10}{m:>14.5f} +- {e:.1e}{pred[name]:>14.5f}{(m - pred[name])/e:>7.2f}"
          f"{ex if ex == '' else format(ex, '>10.3f')}")
h = histogram_chi2(result.histograms, pred["P_mid"])
print(f"\nmiddle-bead histogram vs prediction: chi2/dof = {h['chi2']:.1f}/{h['dof']}, p = {h['p']:.2f}")
print("blocking curve of E_mix (L, error):",
      ", ".join(f"({L}, {e:.1e})" for L, e in blocking_curve(result.block_means, 0)))
print("\nr_end is the mixed (end-bead) estimator; it is not <r>.")
