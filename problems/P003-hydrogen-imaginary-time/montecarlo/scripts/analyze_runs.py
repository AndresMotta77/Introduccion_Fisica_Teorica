"""
analyze_runs.py -- the Monte Carlo part of the analysis, with the refactored package.

    python scripts/analyze_runs.py [--raw DIR] [--predictions FILE]

Reads the runs (results/raw/*.npz) and the deterministic predictions
(results/predictions.json, written by code/predict_all.py; transfer.hydrogen_predictions
recomputes any Coulomb entry), and prints:
  1. every Monte Carlo average against its prediction (z in standard errors)
  2. the middle-bead histograms against their predicted bin probabilities
  3. the three pre-registered extrapolations of E_mix(dtau) for each trial function,
     with the protocol's acceptance rule and central value
The article's tables, figures and error budget are produced by code/analyze.py,
which uses the same formulas.
"""
import argparse
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from hydrogen_pigs import load_result, OBSERVABLE_NAMES                       # noqa: E402
from hydrogen_pigs.statistics import histogram_chi2, extrapolate, central_value   # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.normpath(os.path.join(HERE, "..", "..", "results"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=os.path.join(RESULTS, "raw"))
    ap.add_argument("--predictions", default=os.path.join(RESULTS, "predictions.json"))
    args = ap.parse_args()
    pred = json.load(open(args.predictions))["runs"]
    runs = {os.path.basename(f)[:-4]: load_result(f) for f in sorted(glob.glob(os.path.join(args.raw, "*.npz")))}

    print("1. Monte Carlo vs prediction")
    print(f"{'run':<26}{'observable':<10}{'MC':>13}{'error':>10}{'prediction':>13}{'z':>7}")
    zs = []
    for name, res in runs.items():
        if name not in pred:
            continue
        keys = ["E_mix", "r2_mid"] if name.startswith("Ca") else (
               ["E_mix"] if name.startswith("Cb") else OBSERVABLE_NAMES)
        for key in keys:
            m, e = res.estimate(OBSERVABLE_NAMES.index(key))
            z = (m - pred[name][key])/e if e > 0 else 0.0
            if e > 0:
                zs.append(z)
            print(f"{name:<26}{key:<10}{m:13.6f}{e:10.1e}{pred[name][key]:13.6f}{z:7.2f}")
    zs = np.array(zs)
    print(f"{len(zs)} comparisons: max |z| = {np.max(np.abs(zs)):.2f}, |z| > 3: {int(np.sum(np.abs(zs) > 3))}")

    print("\n2. Middle-bead histograms (tail bins with < 20 expected counts per chain merged)")
    for name, res in runs.items():
        if name[:2] in ("E1", "R_"):
            t = histogram_chi2(res.histograms, np.array(pred[name]["P_mid"]))
            print(f"{name:<26} chi2/dof = {t['chi2']:.1f}/{t['dof']}  p = {t['p']:.3f}")

    print("\n3. Extrapolation of E_mix(dtau)")
    for prefix in ("E1_", "E2_"):
        names = sorted([n for n in runs if n.startswith(prefix)], key=lambda n: -runs[n].config.dtau)
        x = np.array([runs[n].config.dtau for n in names])
        y = np.array([runs[n].estimate(0)[0] for n in names])
        s = np.array([runs[n].estimate(0)[1] for n in names])
        fits = extrapolate(x, y, s)
        print(f"{prefix[:-1]} (alpha = {runs[names[0]].config.alpha}):")
        for model, f in fits.items():
            print(f"  {model:<7} E0 = {f['E0']:.5f} +- {f['dE0']:.1e}  chi2/dof = {f['chi2']:.2f}/{f['dof']}"
                  f"  p = {f['p']:.2f}  drop-largest = {f['drop']:+.1e}  "
                  f"{'accepted' if f['accepted'] else 'rejected'}")
        c = central_value(fits)
        print(f"  central value ({c}): E0 = {fits[c]['E0']:.5f} +- {fits[c]['dE0']:.1e}")


if __name__ == "__main__":
    main()
