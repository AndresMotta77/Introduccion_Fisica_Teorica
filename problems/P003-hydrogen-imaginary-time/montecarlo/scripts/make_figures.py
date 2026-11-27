"""
make_figures.py -- the figures of the Monte Carlo results, written to ../figures/.

    python scripts/make_figures.py

Reads results/raw/*.npz, results/predictions.json and results/curves.json; two
figures need a little extra computation: the sampled paths come from a short new
run (about 10 s), and the slice potential is evaluated from slice_action.py.

  fig1_energy_vs_dtau      mixed energy vs time step, two trial functions, predictions
  fig2_radial_density      middle-bead histogram vs prediction and exact 4 r^2 e^{-2r}
  fig3_sampled_paths       what a sampled path looks like
  fig4_slice_potential     the potential seen by one slice vs -1/r
  fig5_z_scores            every Monte Carlo average vs its exact prediction
  fig6_primitive           the primitive weight diverges as the cutoff goes to zero
  fig7_mixed_vs_pure       end-bead (mixed) vs middle-bead (pure) <r>
  fig8_diagnostics         block averages and blocking curves
"""
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))

from hydrogen_pigs import RunConfig, simulate, load_result, OBSERVABLE_NAMES      # noqa: E402
from hydrogen_pigs.constants import POT_COULOMB                                  # noqa: E402
from hydrogen_pigs import plotting as P                                          # noqa: E402
from hydrogen_pigs.slice_action import slice_action, gauss_legendre              # noqa: E402
from hydrogen_pigs.statistics import extrapolate, model_quadratic, blocking_curve   # noqa: E402
from hydrogen_pigs.reference.radial import hydrogen_1s                           # noqa: E402

RESULTS = os.path.normpath(os.path.join(HERE, "..", "..", "results"))
OUT = os.path.normpath(os.path.join(HERE, "..", "figures"))
DT_LABEL = {0.5: "1/2", 0.25: "1/4", 0.125: "1/8", 0.0625: "1/16", 0.03125: "1/32"}


def main():
    os.makedirs(OUT, exist_ok=True)
    P.use_style()
    pred = json.load(open(os.path.join(RESULTS, "predictions.json")))
    curves = json.load(open(os.path.join(RESULTS, "curves.json")))
    runs = {os.path.basename(f)[:-4]: load_result(f)
            for f in sorted(glob.glob(os.path.join(RESULTS, "raw", "*.npz")))}

    def sweep(prefix):
        names = sorted([n for n in runs if n.startswith(prefix)], key=lambda n: -runs[n].config.dtau)
        x = np.array([runs[n].config.dtau for n in names])
        est = np.array([runs[n].estimate(0) for n in names])
        return names, x, est[:, 0], est[:, 1]

    # 1. energy vs dtau
    sweeps = []
    for prefix, key, label in (("E1_", "E_mix_inf_0.8", r"$E_{\rm mix}$, $\alpha=0.8$"),
                               ("E2_", "E_mix_inf_1.2", r"$E_{\rm mix}$, $\alpha=1.2$")):
        names, x, y, s = sweep(prefix)
        fit = extrapolate(x, y, s)["p=1,2"]["params"]
        sweeps.append(dict(label=label, dtau=x, energy=y, error=s, curve_key=key,
                           predicted=[pred["runs"][n]["E_mix"] for n in names],
                           fit=lambda xx, f=fit: model_quadratic(xx, *f)))
    P.save(P.energy_vs_dtau(sweeps, curves), os.path.join(OUT, "fig1_energy_vs_dtau"))

    # 2. radial density at dtau = 1/8
    name = "R_a0.8_dt0.125_T32"
    H = runs[name].histograms
    frac = H/H.sum(axis=1, keepdims=True)
    edges = np.arange(0.0, 10.0 + 1e-9, 0.25)
    exact = hydrogen_1s(bin_edges=edges)["P_bin"]
    P.save(P.radial_histogram(edges, frac.mean(0)[:-1], frac.std(0, ddof=1)[:-1]/np.sqrt(len(frac)),
                              np.array(pred["runs"][name]["P_mid"])[:-1], exact, "1/8"),
           os.path.join(OUT, "fig2_radial_density"))

    # 3. sampled paths (short new run, dtau = 1/8, T = 16)
    cfg = RunConfig(dtau=0.125, T=16.0, alpha=0.8, n_chains=12, n_warmup=2000, n_blocks=1,
                    block_size=1, segment_time=1.0, seed=2026)
    res = simulate(cfg)
    P.save(P.sampled_paths(res.final_paths, cfg.dtau), os.path.join(OUT, "fig3_sampled_paths"))

    # 4. slice potential I(x, x)/dtau
    gl = gauss_legendre(16)
    r = np.linspace(1e-3, 2.5, 300)
    pots, labels, dts = [], [], []
    for dt in (0.5, 0.125, 0.03125):
        pots.append(np.array([slice_action(0, 0, ri, 0, 0, ri, dt, POT_COULOMB, 0.0, *gl) for ri in r])/dt)
        labels.append(rf"Kole–De Raedt, $\Delta\tau={DT_LABEL[dt]}$")
        dts.append(dt)
    P.save(P.slice_potential(r, pots, labels, dts), os.path.join(OUT, "fig4_slice_potential"))

    # 5. z-scores of every comparison
    groups = {"$E_{\\rm mix}$": [], "end $\\langle r\\rangle$": [], "mid $\\langle r\\rangle$": [],
              "mid $\\langle 1/r\\rangle$": [], "mid $\\langle r^2\\rangle$": []}
    glabels = list(groups)
    flagged = None
    for n, res_ in runs.items():
        if n not in pred["runs"]:
            continue
        keys = ["E_mix", "r2_mid"] if n.startswith("Ca") else (["E_mix"] if n.startswith("Cb") else OBSERVABLE_NAMES)
        for k in keys:
            i = OBSERVABLE_NAMES.index(k)
            m, e = res_.estimate(i)
            if e == 0:
                continue
            z = (m - pred["runs"][n][k])/e
            groups[glabels[i]].append(z)
            if abs(z) > 3:
                flagged = (glabels[i], z, f"α=1.2, Δτ=1/2; repeat\nwith 4× statistics: z=−0.8")
    P.save(P.z_scores(groups, flagged), os.path.join(OUT, "fig5_z_scores"))

    # 6. primitive divergence (deterministic, dtau = 1/4)
    ps = pred["primitive_sweep"]
    kdr = [c for d, c in zip(curves["dtau"], curves["E_eig"]) if abs(d - 0.25) < 1e-9][0]
    P.save(P.primitive_divergence([e["eta"] for e in ps], [e["E_eig"] for e in ps], kdr, "1/4"),
           os.path.join(OUT, "fig6_primitive"))

    # 7. mixed vs pure <r> (radial runs)
    names = sorted([n for n in runs if n.startswith("R_")], key=lambda n: -runs[n].config.dtau)
    x = np.array([runs[n].config.dtau for n in names])
    re_ = np.array([runs[n].estimate(1) for n in names]); rm = np.array([runs[n].estimate(2) for n in names])
    P.save(P.mixed_vs_pure(x, re_[:, 0], re_[:, 1], rm[:, 0], rm[:, 1],
                           [pred["runs"][n]["r_end"] for n in names], [pred["runs"][n]["r_mid"] for n in names],
                           [d for d in curves["dtau"] if d <= 0.27],
                           [c for d, c in zip(curves["dtau"], curves["r_mid_inf"]) if d <= 0.27], 0.8),
           os.path.join(OUT, "fig7_mixed_vs_pure"))

    # 8. diagnostics
    main_run = runs["E1_a0.8_dt0.125"]
    curves_by_run = []
    for n, lab in (("E1_a0.8_dt0.5", r"E1, $\Delta\tau=1/2$"), ("E1_a0.8_dt0.125", r"E1, $\Delta\tau=1/8$"),
                   ("E1_a0.8_dt0.03125", r"E1, $\Delta\tau=1/32$")):
        curves_by_run.append((lab, blocking_curve(runs[n].block_means, 0), runs[n].estimate(0)[1]))
    P.save(P.diagnostics(main_run.block_means, 0, main_run.config.block_size, curves_by_run),
           os.path.join(OUT, "fig8_diagnostics"))
    print("figures written to", OUT)


if __name__ == "__main__":
    main()
