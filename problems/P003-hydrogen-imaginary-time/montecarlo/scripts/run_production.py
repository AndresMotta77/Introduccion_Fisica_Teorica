"""
run_production.py -- the pre-registered runs of protocol.md section 5, with the
refactored package. Same jobs, parameters and seeds as code/run_all.py, so the output
is identical to results/raw/*.npz (tests/test_regression.py checks one job in full).

    python scripts/run_production.py [--out DIR] [job-prefix ...]

Jobs already present in DIR are skipped. About 1.5 h on two cores for all of them.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from hydrogen_pigs import RunConfig, simulate                                     # noqa: E402
from hydrogen_pigs.constants import POT_HARMONIC, POT_PRIMITIVE, TRIAL_GAUSS      # noqa: E402


def production_jobs():
    """(name, RunConfig) for every pre-registered run."""
    jobs = []
    for dt in (0.5, 0.125):                                    # C-a oscillator control
        jobs.append((f"Ca_osc_dt{dt}", RunConfig(dtau=dt, T=8.0, alpha=0.7, potential=POT_HARMONIC,
                     trial=TRIAL_GAUSS, n_chains=32, n_warmup=500, n_blocks=80, block_size=50,
                     segment_time=1.0, seed=101 + int(1/dt))))
    jobs.append(("Cb_exact_dt0.125", RunConfig(dtau=0.125, T=8.0, alpha=1.0, n_chains=16,     # C-b
                 n_warmup=200, n_blocks=10, block_size=50, segment_time=1.0, seed=201)))
    for eta in (0.3, 0.1):                                     # C-c primitive with cutoff
        jobs.append((f"Cc_prim_eta{eta}", RunConfig(dtau=0.25, T=8.0, alpha=0.8,
                     potential=POT_PRIMITIVE, eta=eta, n_chains=32, n_warmup=500, n_blocks=40,
                     block_size=50, segment_time=1.0, seed=301 + int(100*eta))))
    for k, dt in enumerate((0.5, 0.25, 0.125, 0.0625, 0.03125)):        # E1 main sweep
        jobs.append((f"E1_a0.8_dt{dt}", RunConfig(dtau=dt, T=16.0, alpha=0.8, n_chains=64,
                     n_warmup=1000, n_blocks=300, block_size=50, segment_time=1.0, seed=1000 + k)))
    for k, dt in enumerate((0.5, 0.25, 0.125, 0.0625)):                 # E2 second trial function
        jobs.append((f"E2_a1.2_dt{dt}", RunConfig(dtau=dt, T=16.0, alpha=1.2, n_chains=64,
                     n_warmup=1000, n_blocks=300, block_size=50, segment_time=1.0, seed=2000 + k)))
    for k, T in enumerate((8.0, 32.0)):                                 # P projection length
        jobs.append((f"P_a0.8_dt0.125_T{int(T)}", RunConfig(dtau=0.125, T=T, alpha=0.8, n_chains=64,
                     n_warmup=1000, n_blocks=300, block_size=50, segment_time=1.0, seed=3000 + k)))
    for k, dt in enumerate((0.25, 0.125, 0.0625)):                      # R radial density
        jobs.append((f"R_a0.8_dt{dt}_T32", RunConfig(dtau=dt, T=32.0, alpha=0.8, n_chains=64,
                     n_warmup=1000, n_blocks=200, block_size=50, segment_time=4.0, seed=4000 + k)))
    return jobs


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("prefixes", nargs="*", help="run only jobs whose name starts with one of these")
    parser.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "..", "results", "raw"))
    args = parser.parse_args()
    os.makedirs(args.out, exist_ok=True)
    for name, cfg in production_jobs():
        if args.prefixes and not any(name.startswith(p) for p in args.prefixes):
            continue
        path = os.path.join(args.out, name + ".npz")
        if os.path.exists(path):
            print("skip", name, flush=True)
            continue
        result = simulate(cfg)
        result.save(path)
        m, e = result.estimate(0)
        acc_s, acc_e = result.acceptance_rates()
        print(f"{name:<26} M={cfg.n_slices:<5} seg={cfg.segment_slices:<4} {result.elapsed:7.1f}s "
              f"acc={acc_s:.2f}/{acc_e:.2f} E_mix={m:.6f}+-{e:.1e}", flush=True)


if __name__ == "__main__":
    main()
