"""
analyze.py -- everything the article reports, from ../results/raw/*.npz,
../results/predictions.json, ../results/curves.json, ../results/radial_reference.json.

Prints all numbers to stdout (analyze.out), writes ../results/summary.json, the
LaTeX table fragments ../results/tables/*.tex that the article inputs, and the
figures ../results/figures/*.pdf (+ .png).

Statistics: chains are independent, so the error of a run average is the standard
deviation of the 64 (or 32, 16) chain means over sqrt(n_chains). Histograms: each
chain's bin fractions are one sample; per-bin error from the chain-to-chain spread.
Fits: weighted least squares (scipy.optimize.curve_fit, absolute_sigma=True).

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1, matplotlib (see output)
"""
import json, os, glob
import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import chi2 as chi2dist
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
os.makedirs(os.path.join(RES, "tables"), exist_ok=True)
os.makedirs(os.path.join(RES, "figures"), exist_ok=True)
pred = json.load(open(os.path.join(RES, "predictions.json")))
curves = json.load(open(os.path.join(RES, "curves.json")))
ref = json.load(open(os.path.join(RES, "radial_reference.json")))
BLUE, ORANGE, AQUA, GREY = "#2a78d6", "#eb6834", "#1baf7a", "#6b6b6b"
QN = ["E_mix", "r_end", "r_mid", "invr_mid", "r2_mid"]


def pigs_blocking(outs, q):
    """Same as pigs.blocking_curve (copied to keep analyze.py free of numba)."""
    data = outs[:, :, q]
    nc, nb = data.shape
    res = []
    L = 1
    while nb//L >= 8:
        k = nb//L
        bl = data[:, :k*L].reshape(nc, k, L).mean(axis=2)
        res.append((L, np.sqrt(bl.var(ddof=1)/(nc*k))))
        L *= 2
    return res

print("matplotlib", matplotlib.__version__)
runs = {}
for f in sorted(glob.glob(os.path.join(RES, "raw", "*.npz"))):
    d = np.load(f, allow_pickle=False)
    name = os.path.basename(f)[:-4]
    outs = d["outs"]
    nc = outs.shape[0]
    cm = outs.mean(axis=1)                     # chain means (nc, 5)
    mean = cm.mean(axis=0)
    err = cm.std(axis=0, ddof=1)/np.sqrt(nc)
    runs[name] = dict(outs=outs, hists=d["hists"], accs=d["accs"], M=int(d["M"]),
                      params=json.loads(str(d["params"])), mean=mean, err=err,
                      elapsed=float(d["elapsed"]), nc=nc)

# ------------------------------------------------------------- 1. run vs prediction
print("\n=== 1. Monte Carlo vs deterministic prediction (same dtau, M, trial) ===")
print(f"{'run':<26}{'quantity':<10}{'MC':>14}{'err':>10}{'predicted':>14}{'z':>8}")
zs_E, zs_all, rows = [], [], []
for name, R in runs.items():
    P = pred["runs"].get(name)
    if P is None:
        continue
    if name.startswith("Ca_"):
        qs = [("E_mix", 0), ("r2_mid", 4)]
    elif name.startswith("Cb_"):
        qs = [("E_mix", 0)]
    else:
        qs = [("E_mix", 0), ("r_end", 1), ("r_mid", 2), ("invr_mid", 3), ("r2_mid", 4)]
    for q, i in qs:
        m, e, p = R["mean"][i], R["err"][i], P[q]
        if e == 0:
            z = 0.0 if abs(m - p) < 1e-12 else np.inf
        else:
            z = (m - p)/e
        print(f"{name:<26}{q:<10}{m:14.6f}{e:10.1e}{p:14.6f}{z:8.2f}")
        rows.append(dict(run=name, q=q, mc=m, err=e, pred=p, z=z))
        if e > 0:
            zs_all.append(z)
            if q == "E_mix":
                zs_E.append(z)
zs_E = np.array(zs_E); zs_all = np.array(zs_all)
chi2E = float(np.sum(zs_E**2)); pE = float(chi2dist.sf(chi2E, len(zs_E)))
print(f"\nEnergy averages: chi2 = {chi2E:.2f} for {len(zs_E)} runs, p = {pE:.3f}; max |z| = {np.max(np.abs(zs_E)):.2f}")
print(f"All averages: {len(zs_all)} comparisons, max |z| = {np.max(np.abs(zs_all)):.2f}, "
      f"|z| > 2: {int(np.sum(np.abs(zs_all) > 2))}, |z| > 3: {int(np.sum(np.abs(zs_all) > 3))}")
if "Cb_exact_dt0.125" in runs:
    dev = np.max(np.abs(runs["Cb_exact_dt0.125"]["outs"][:, :, 0] + 0.5))
    print(f"C-b exact trial: max |block mean of E_L + 1/2| = {dev:.1e}")

# ------------------------------------------------------------- 2. histograms
print("\n=== 2. Middle-bead radial histograms vs predicted bin probabilities ===")
edges = np.array(ref["bins"] + [25.0])
Pex = np.array(ref["P_bin"] + [1.0 - float(np.sum(ref["P_bin"]))])
hist_res = {}
for name, R in runs.items():
    if not (name.startswith("R_") or name.startswith("E1_")):
        continue
    H = R["hists"]
    frac = H/H.sum(axis=1, keepdims=True)
    pm = frac.mean(axis=0); pe = frac.std(axis=0, ddof=1)/np.sqrt(R["nc"])
    Ppred = np.array(pred["runs"][name]["P_mid"])
    Ntot = H.sum()
    nc = R["nc"]
    # (a) pre-registered: bins with expected count >= 10 (in total)
    ok = (Ppred*Ntot >= 10) & (pe > 0)
    c2 = float(np.sum(((pm[ok] - Ppred[ok])/pe[ok])**2)); dof = int(ok.sum())
    # (b) post hoc (added after (a) failed for E1 at dtau = 1/2 because of tail bins in
    #     which most chains have zero counts, where the chain-to-chain error is not
    #     usable): bins with expected count >= 20 per chain kept, all others merged
    #     into one tail bin.
    keep = Ppred*Ntot/nc >= 20
    fr_k = frac[:, keep]; fr_t = frac[:, ~keep].sum(axis=1, keepdims=True)
    F2 = np.hstack([fr_k, fr_t]); P2 = np.append(Ppred[keep], Ppred[~keep].sum())
    X2 = np.append(Pex[keep], Pex[~keep].sum())
    m2 = F2.mean(axis=0); e2 = F2.std(axis=0, ddof=1)/np.sqrt(nc)
    c2b = float(np.sum(((m2 - P2)/e2)**2)); dofb = len(P2)
    c2x = float(np.sum(((m2 - X2)/e2)**2))
    hist_res[name] = dict(pm=pm, pe=pe, Ppred=Ppred, chi2_pre=c2, dof_pre=dof,
                          p_pre=float(chi2dist.sf(c2, dof)), chi2=c2b, dof=dofb,
                          p=float(chi2dist.sf(c2b, dofb)), chi2_exact=c2x,
                          p_exact=float(chi2dist.sf(c2x, dofb)))
    print(f"{name:<26} pre-registered test: chi2/dof = {c2:.1f}/{dof}, p = {hist_res[name]['p_pre']:.3f}; "
          f"tail merged: chi2/dof = {c2b:.1f}/{dofb}, p = {hist_res[name]['p']:.3f}; "
          f"vs exact 4r^2e^-2r (tail merged): chi2/dof = {c2x:.1f}/{dofb}, p = {hist_res[name]['p_exact']:.2g}")

# ------------------------------------------------------------- 3. fits
def f_lin(x, E0, a): return E0 + a*x
def f_quad(x, E0, a, b): return E0 + a*x + b*x**2
def f_pow(x, E0, a, p): return E0 + a*x**p
MODELS = [("p=1", f_lin, [-0.5, 0.01]), ("p=1,2", f_quad, [-0.5, 0.01, 0.0]),
          ("p free", f_pow, [-0.5, 0.01, 1.0])]


def do_fit(x, y, s, fn, p0):
    popt, pcov = curve_fit(fn, x, y, p0=p0, sigma=s, absolute_sigma=True, maxfev=20000)
    c2 = float(np.sum(((y - fn(x, *popt))/s)**2)); dof = len(x) - len(popt)
    pv = float(chi2dist.sf(c2, dof)) if dof > 0 else float("nan")
    return popt, np.sqrt(np.diag(pcov)), c2, dof, pv


def sweep(prefix):
    names = sorted([n for n in runs if n.startswith(prefix)], key=lambda n: -runs[n]["params"]["dtau"])
    x = np.array([runs[n]["params"]["dtau"] for n in names])
    y = np.array([runs[n]["mean"][0] for n in names])
    s = np.array([runs[n]["err"][0] for n in names])
    return names, x, y, s


fits = {}
print("\n=== 3. Extrapolation of E_mix(dtau) ===")
for prefix, label in (("E1_", "alpha=0.8"), ("E2_", "alpha=1.2")):
    names, x, y, s = sweep(prefix)
    if len(x) < 3:
        continue
    fits[label] = {}
    print(f"{label}: dtau = {x.tolist()}")
    for mname, fn, p0 in MODELS:
        if len(x) - len(p0) < 1:
            continue
        try:
            popt, perr, c2, dof, pv = do_fit(x, y, s, fn, p0)
            popt2, perr2, *_ = do_fit(x[1:], y[1:], s[1:], fn, p0) if len(x) - 1 - len(p0) >= 0 else (popt*np.nan, perr*np.nan)
        except Exception as ex:
            print("  fit failed", mname, ex); continue
        drop = popt2[0] - popt[0]
        accepted = (pv > 0.05) and (abs(drop) < perr[0])
        fits[label][mname] = dict(E0=popt[0], dE0=perr[0], params=popt.tolist(), perr=perr.tolist(),
                                  chi2=c2, dof=dof, p=pv, drop=drop, accepted=bool(accepted))
        extra = f" p={popt[2]:.2f}+-{perr[2]:.2f}" if mname == "p free" else ""
        print(f"  {mname:<7} E0 = {popt[0]:.6f} +- {perr[0]:.1e}  chi2/dof = {c2:.2f}/{dof}  p = {pv:.2f}"
              f"  drop-largest change = {drop:+.1e}{extra}  {'ACCEPTED' if accepted else 'rejected'}")
    # same fits applied to the noise-free predictions at the same points (model check)
    yp = np.array([pred["runs"][n]["E_mix"] for n in names])
    for mname, fn, p0 in MODELS:
        if len(x) - len(p0) < 1:
            continue
        popt, *_ = do_fit(x, yp, s, fn, p0)
        fits[label].setdefault("model_check", {})[mname] = popt[0]
        print(f"  [model check] same fit on the deterministic E_mix at these points: E0 = {popt[0]:.6f}")

# central value and budget (protocol addendum)
budget = {}
if "alpha=0.8" in fits:
    F = fits["alpha=0.8"]
    order = ["p=1", "p=1,2", "p free"]
    acc = [m for m in order if m in F and F[m]["accepted"]]
    central = acc[0] if acc else "p=1"
    if not acc:
        print("  WARNING: no fit accepted; central value from p=1 (criterion 6 failed)")
    E0 = F[central]["E0"]
    stat = F[central]["dE0"]
    spread = max([abs(F[m]["E0"] - E0) for m in acc if m != central] + [0.0])
    extrap = float(np.hypot(spread, F[central]["drop"]))
    proj = max(abs(pred["runs"][n]["E_mix"] - pred["runs"][n]["E_mix_inf"]) for n in sweep("E1_")[0])
    quadb = 1e-6
    trial = float("nan")
    if "alpha=1.2" in fits:
        F2 = fits["alpha=1.2"]
        m2 = central if central in F2 else "p=1"
        trial = abs(E0 - F2[m2]["E0"])
    tot = float(np.sqrt(stat**2 + extrap**2 + proj**2 + quadb**2 + (trial if np.isfinite(trial) else 0)**2))
    budget = dict(central_model=central, E0=E0, stat=stat, extrap=extrap, spread=spread,
                  drop=F[central]["drop"], proj=proj, quad=quadb, trial=trial, total=tot)
    print("\n=== 4. E_1s and error budget (alpha = 0.8, central model %s) ===" % central)
    for k in ("stat", "extrap", "proj", "quad", "trial", "total"):
        print(f"  {k:<7} {budget[k]:.1e}")
    print(f"  E_1s = {E0:.5f} +- {tot:.5f}   (E_1s + 1/2 = {E0+0.5:+.1e} = {(E0+0.5)/tot:+.2f} sigma)")
    if "alpha=1.2" in fits:
        F2 = fits["alpha=1.2"]
        m2 = central if central in F2 else "p=1"
        d = F[m2]["E0"] - F2[m2]["E0"]
        comb = np.hypot(F[m2]["dE0"], F2[m2]["dE0"])
        print(f"  E1 vs E2 ({m2} fits): difference {d:+.1e}, combined sigma {comb:.1e}, ratio {d/comb:+.2f}")
        budget["E1_E2_ratio"] = d/comb
        budget["E1_E2_model"] = m2

# ------------------------------------------------------------- 4b. secondary joint fit (not pre-registered)
joint = {}
if "alpha=0.8" in fits and "alpha=1.2" in fits:
    n1, x1, y1, s1 = sweep("E1_"); n2, x2, y2, s2 = sweep("E2_")
    X = np.concatenate([x1, x2]); Y = np.concatenate([y1, y2]); Sg = np.concatenate([s1, s2])
    G = np.concatenate([np.zeros(len(x1)), np.ones(len(x2))])
    def f_joint(xg, E0, a1, b1, a2, b2):
        x, g = xg
        return E0 + np.where(g == 0, a1*x + b1*x**2, a2*x + b2*x**2)
    popt, pcov = curve_fit(f_joint, (X, G), Y, p0=[-0.5, 0.01, 0, -0.01, 0], sigma=Sg, absolute_sigma=True)
    c2 = float(np.sum(((Y - f_joint((X, G), *popt))/Sg)**2)); dof = len(Y) - 5
    joint = dict(E0=popt[0], dE0=float(np.sqrt(pcov[0, 0])), chi2=c2, dof=dof, p=float(chi2dist.sf(c2, dof)))
    print(f"\n=== 4b. Secondary (not pre-registered): E1 and E2 jointly, common E0, p=1,2 each ===")
    print(f"  E0 = {popt[0]:.6f} +- {joint['dE0']:.1e}  chi2/dof = {c2:.2f}/{dof}  p = {joint['p']:.2f}")

# ------------------------------------------------------------- 5. pure moments
print("\n=== 5. Pure (middle-bead) moments, radial runs (T = 32) ===")
rnames = sorted([n for n in runs if n.startswith("R_")], key=lambda n: -runs[n]["params"]["dtau"])
pure = {}
if rnames:
    x = np.array([runs[n]["params"]["dtau"] for n in rnames])
    for q, i, exact in (("r_mid", 2, 1.5), ("invr_mid", 3, 1.0), ("r2_mid", 4, 3.0), ("r_end", 1, None)):
        y = np.array([runs[n]["mean"][i] for n in rnames]); s = np.array([runs[n]["err"][i] for n in rnames])
        line = "  ".join(f"{yy:.4f}+-{ss:.1e}" for yy, ss in zip(y, s))
        if q != "r_end":
            popt, perr, c2, dof, pv = do_fit(x, y, s, f_lin, [exact, 0.1])
            pure[q] = dict(x=x.tolist(), y=y.tolist(), s=s.tolist(), X0=popt[0], dX0=perr[0], chi2=c2, dof=dof)
            print(f"  {q:<9} {line}   linear extrapolation: {popt[0]:.4f} +- {perr[0]:.1e} (exact {exact}, "
                  f"chi2/dof {c2:.1f}/{dof})")
        else:
            pure[q] = dict(x=x.tolist(), y=y.tolist(), s=s.tolist())
            print(f"  {q:<9} {line}   (mixed estimator, NOT <r>)")
    Evir = [-0.5*runs[n]["mean"][3] for n in rnames]
    print("  virial energy -<1/r>_mid/2:", "  ".join(f"{e:.4f}" for e in Evir))

# ------------------------------------------------------------- 5b. blocking vs chain-mean error
print("\n=== 5b. Blocking plateau vs chain-mean error (energy), production runs ===")
bratios = []
for name in sorted(runs):
    if name[:2] not in ("E1", "E2", "P_", "R_"):
        continue
    bc = pigs_blocking(runs[name]["outs"], 0)
    plateau = max(e for L, e in bc[-3:])
    ratio = plateau/runs[name]["err"][0]
    bratios.append(ratio)
    print(f"  {name:<26} chain-mean error {runs[name]['err'][0]:.2e}  blocking plateau {plateau:.2e}  ratio {ratio:.2f}")

# ------------------------------------------------------------- 6. other numbers
print("\n=== 6. Other numbers ===")
for name in sorted(runs):
    R = runs[name]; a = R["accs"].sum(0)
    print(f"  {name:<26} M={R['M']:<5} l={R['params']['lseg']:<4} chains={R['nc']:<3} "
          f"acc_int={a[0]/max(a[1],1):.2f} acc_end={a[2]/a[3]:.2f} wall={R['elapsed']:.0f}s")
print("  primitive control (deterministic, dtau = 1/4):")
for e in pred["primitive_sweep"]:
    print(f"    eta={e['eta']:<6} E_eig={e['E_eig']:.6f}  eta*E={e['eta']*e['E_eig']:+.4f}")
print("  Table II:", json.dumps(pred["tableII"]))

# ------------------------------------------------------------- tables
def fmt_pm(m, e, nd=5):
    return f"${m:.{nd}f}({int(round(e*10**nd))})$" if e > 0 else f"${m:.{nd}f}$"

T1 = []
order = ["Ca_osc_dt0.5", "Ca_osc_dt0.125", "Cb_exact_dt0.125", "Cc_prim_eta0.3", "Cc_prim_eta0.1"] + \
        [n for n, *_ in [sweep("E1_")]][0] + [n for n, *_ in [sweep("E2_")]][0] + \
        sorted([n for n in runs if n.startswith("P_")]) + rnames
labels = {"Ca": "oscillator", "Cb": "exact $\\Psi_T$", "Cc": "primitive", "E1": "", "E2": "", "P_": "", "R_": ""}
for n in order:
    if n not in runs or n not in pred["runs"]:
        continue
    R = runs[n]; P = pred["runs"][n]; pr = R["params"]
    dt = pr["dtau"]; dts = {0.5: "1/2", 0.25: "1/4", 0.125: "1/8", 0.0625: "1/16", 0.03125: "1/32"}[dt]
    if n.startswith("Ca"):
        what = f"osc., $a={pr['alpha']}$"
    elif n.startswith("Cb"):
        what = "$\\alpha=1$"
    elif n.startswith("Cc"):
        what = f"prim., $\\eta={pr['eta']}$"
    else:
        what = f"$\\alpha={pr['alpha']}$"
    z = (R["mean"][0] - P["E_mix"])/R["err"][0] if R["err"][0] > 0 else 0.0
    T1.append(f"{what} & {dts} & {int(pr['T'])} & {fmt_pm(R['mean'][0], R['err'][0])} & ${P['E_mix']:.5f}$ & ${z:+.1f}$ \\\\")
open(os.path.join(RES, "tables", "runs.tex"), "w").write("\n".join(T1) + "\n")

if budget:
    B = budget
    lines = [
        f"statistical (fit error, central fit) & ${B['stat']*1e4:.1f}$ \\\\",
        f"extrapolation (fit spread, drop-largest) & ${B['extrap']*1e4:.1f}$ \\\\",
        f"projection length ($T=16$) & ${B['proj']*1e4:.1f}$ \\\\",
        f"trial function ($\\alpha=0.8$ vs $1.2$) & ${B['trial']*1e4:.1f}$ \\\\",
        f"slice-action quadrature & $<0.01$ \\\\",
        f"\\hline total (quadrature sum) & ${B['total']*1e4:.1f}$ \\\\",
    ]
    open(os.path.join(RES, "tables", "budget.tex"), "w").write("\n".join(lines) + "\n")

# ------------------------------------------------------------- figures
plt.rcParams.update({"font.size": 8, "font.family": "serif", "axes.linewidth": 0.6,
                     "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.0})
cx = np.array(curves["dtau"])
fig, ax = plt.subplots(figsize=(3.4, 2.6))
ax.axhline(-0.5, color="black", lw=0.6, ls=":")
ax.plot(cx, curves["E_eig"], color=GREY, lw=1.0, label=r"$-\ln\lambda_0/\Delta\tau$ (S04)")
for prefix, key, col, lab in (("E1_", "E_mix_inf_0.8", BLUE, r"$E_{\rm mix}$, $\alpha=0.8$"),
                              ("E2_", "E_mix_inf_1.2", ORANGE, r"$E_{\rm mix}$, $\alpha=1.2$")):
    ax.plot(cx, curves[key], color=col, lw=0.8, ls="--")
    names, x, y, s = sweep(prefix)
    ax.errorbar(x, y, yerr=s, fmt="o", ms=3, color=col, capsize=1.5, elinewidth=0.7, label=lab)
    lab2 = "alpha=0.8" if prefix == "E1_" else "alpha=1.2"
    if lab2 in fits and "p=1,2" in fits[lab2]:
        pp = fits[lab2]["p=1,2"]["params"]
        xx = np.linspace(0, 0.52, 50)
        ax.plot(xx, f_quad(xx, *pp), color=col, lw=0.6, alpha=0.7)
ax.set_xlim(0, 0.52)
ax.set_xlabel(r"$\Delta\tau$ (hartree$^{-1}$)")
ax.set_ylabel(r"energy (hartree)")
ax.legend(frameon=False, fontsize=6.5, loc="upper left")
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(os.path.join(RES, "figures", f"fig_energy.{ext}"), dpi=200)

FIGRUN = "R_a0.8_dt0.125_T32"
if rnames:
    nR = FIGRUN
    H = hist_res[nR]
    cen = 0.5*(edges[:-2] + edges[1:-1]); wdt = 0.25
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.4, 3.2), sharex=True,
                                 gridspec_kw=dict(height_ratios=[2.2, 1]))
    rr = np.linspace(0, 10, 400)
    a1.plot(rr, 4*rr**2*np.exp(-2*rr), color="black", lw=0.8, label=r"exact $4r^2e^{-2r}$")
    a1.step(edges[:-1], np.append(H["Ppred"][:-1], H["Ppred"][-2])/wdt, where="post", color=GREY, lw=0.7,
            label=r"predicted, $\Delta\tau=%s$" % "1/8")
    a1.errorbar(cen, H["pm"][:-1]/wdt, yerr=H["pe"][:-1]/wdt, fmt="o", ms=2.2, color=BLUE,
                elinewidth=0.6, capsize=0, label="Monte Carlo, middle bead")
    a1.set_ylabel(r"$P(r)$ (bohr$^{-1}$)")
    a1.legend(frameon=False, fontsize=6.5)
    zp = (H["pm"][:-1] - H["Ppred"][:-1])/np.where(H["pe"][:-1] > 0, H["pe"][:-1], np.inf)
    zx = (H["pm"][:-1] - Pex[:-1])/np.where(H["pe"][:-1] > 0, H["pe"][:-1], np.inf)
    a2.axhline(0, color="black", lw=0.5)
    a2.plot(cen, zp, "o", ms=2.2, color=BLUE, label="vs predicted")
    a2.plot(cen, zx, "s", ms=2.0, mfc="none", mec=ORANGE, mew=0.6, label="vs exact")
    a2.set_ylabel(r"residual / $\sigma$")
    a2.set_xlabel(r"$r$ (bohr)")
    a2.set_xlim(0, 8)
    a2.legend(frameon=False, fontsize=6, ncol=2, loc="upper right")
    fig.tight_layout()
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(RES, "figures", f"fig_radial.{ext}"), dpi=200)

summary = dict(rows=rows, chi2E=chi2E, pE=pE, fits=fits, budget=budget,
               hist={k: {kk: (vv.tolist() if isinstance(vv, np.ndarray) else vv) for kk, vv in v.items()}
                     for k, v in hist_res.items()},
               pure=pure)
json.dump(summary, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=float)
print("\nwritten summary.json, tables/, figures/")

# ------------------------------------------------------------- numbers.tex (macros for the article)
def sci(x, nd=1):
    m, e = f"{x:.{nd}e}".split("e")
    return f"{m}\\times10^{{{int(e)}}}"

def pm_paren(m, e, nd):
    return f"{m:.{nd}f}({int(round(e*10**nd))})"

N = {}
N["nRuns"] = str(len([n for n in runs if n in pred["runs"]]))
N["chiE"] = f"{chi2E:.1f}"; N["nE"] = str(len(zs_E)); N["pE"] = f"{pE:.2f}"
N["nComp"] = str(len(zs_all)); N["maxZ"] = f"{np.max(np.abs(zs_all)):.1f}"
N["nZtwo"] = str(int(np.sum(np.abs(zs_all) > 2))); N["nZthree"] = str(int(np.sum(np.abs(zs_all) > 3)))
N["cpuHours"] = f"{sum(R['elapsed'] for R in runs.values())/3600:.1f}"
for r_ in rows:
    if r_["run"].startswith("Ca_") and r_["q"] == "E_mix":
        N["zOsc" + ("A" if "0.5" in r_["run"] else "B")] = f"{r_['z']:+.1f}"
    if r_["run"].startswith("Cc_") and r_["q"] == "E_mix":
        tag = "A" if "0.3" in r_["run"] else "B"
        N["zPrim" + tag] = f"{r_['z']:+.1f}"
        N["EPrim" + tag] = pm_paren(r_["mc"], r_["err"], 4)
        N["EPrimPred" + tag] = f"{r_['pred']:.4f}"
ps = {e["eta"]: e["E_eig"] for e in pred["primitive_sweep"]}
N["primEtaA"] = f"{ps[0.01]:.1f}"; N["primEtaB"] = f"{ps[0.001]:.0f}"; N["primEtaProd"] = f"{0.001*ps[0.001]:.2f}"
N["primEtaC"] = f"{ps[0.3]:.4f}"; N["primEtaD"] = f"{ps[0.1]:.4f}"; N["primEtaE"] = f"{ps[0.03]:.3f}"
tII = pred["tableII"]
N["tIIeigA"] = sci(tII["0.05"]["E_eig"] + 0.5); N["tIItdA"] = sci(tII["0.05"]["E_td"] + 0.5)
N["tIIeigB"] = sci(tII["0.025"]["E_eig"] + 0.5); N["tIItdB"] = sci(tII["0.025"]["E_td"] + 0.5)
for lab, tag in (("alpha=0.8", "A"), ("alpha=1.2", "B")):
    if lab in fits:
        for mname, mt in (("p=1", "Lin"), ("p=1,2", "Quad"), ("p free", "Pow")):
            if mname in fits[lab]:
                f_ = fits[lab][mname]
                N[f"fit{mt}{tag}"] = pm_paren(f_["E0"], f_["dE0"], 5)
                N[f"fit{mt}{tag}chi"] = f"{f_['chi2']:.1f}/{f_['dof']}"
                N[f"fit{mt}{tag}p"] = f"{f_['p']:.2f}"
                N[f"fit{mt}{tag}drop"] = sci(f_["drop"])
                N[f"fit{mt}{tag}acc"] = "accepted" if f_["accepted"] else "rejected"
                if mname == "p free":
                    N[f"fitPow{tag}exp"] = pm_paren(f_["params"][2], f_["perr"][2], 2)
        for mname, mt in (("p=1", "Lin"), ("p=1,2", "Quad"), ("p free", "Pow")):
            if "model_check" in fits[lab] and mname in fits[lab]["model_check"]:
                N[f"fitCheck{mt}{tag}"] = f"{fits[lab]['model_check'][mname]:.5f}"
if budget:
    N["Eres"] = f"{budget['E0']:.5f}"; N["Etot"] = f"{budget['total']:.5f}"
    N["EresPM"] = pm_paren(budget["E0"], budget["total"], 4)
    N["Estat"] = f"{budget['stat']*1e4:.1f}"; N["Eextrap"] = f"{budget['extrap']*1e4:.1f}"
    N["Eproj"] = f"{budget['proj']*1e4:.2f}"; N["Etrial"] = f"{budget['trial']*1e4:.1f}"
    N["Edev"] = f"{(budget['E0']+0.5)/budget['total']:+.1f}"
    N["Ecentral"] = {"p=1": "$p=1$ fixed", "p=1,2": "the joint $p=1,2$ fit", "p free": "free $p$"}[budget["central_model"]]
    if "E1_E2_ratio" in budget:
        N["EoneEtwo"] = f"{abs(budget['E1_E2_ratio']):.1f}"
    N["targetMet"] = "is met" if budget["total"] <= 1e-3 else "is not met"
    N["Etotsci"] = sci(budget["total"])
if rnames:
    nR = FIGRUN
    H = hist_res[nR]
    H16 = hist_res["R_a0.8_dt0.0625_T32"]
    N["histPsixteen"] = f"{H16['p']:.2f}"; N["histPXsixteen"] = f"{H16['p_exact']:.2f}"
    N["histChiXsixteen"] = f"{H16['chi2_exact']:.1f}/{H16['dof']}"
    N["histChi"] = f"{H['chi2']:.1f}/{H['dof']}"; N["histP"] = f"{H['p']:.2f}"
    N["histChiX"] = f"{H['chi2_exact']:.0f}/{H['dof']}"; N["histPX"] = sci(H["p_exact"])
    N["histChiPre"] = f"{H['chi2_pre']:.1f}/{H['dof_pre']}"; N["histPPre"] = f"{H['p_pre']:.2f}"
    for q, tag in (("r_mid", "R"), ("invr_mid", "Inv"), ("r2_mid", "Rsq")):
        if q in pure:
            N[f"pure{tag}"] = pm_paren(pure[q]["X0"], pure[q]["dX0"], 3)
            N[f"pure{tag}chi"] = f"{pure[q]['chi2']:.1f}/{pure[q]['dof']}"
    N["rMidLast"] = pm_paren(runs[nR]["mean"][2], runs[nR]["err"][2], 3)
    N["rEndLast"] = pm_paren(runs[nR]["mean"][1], runs[nR]["err"][1], 3)
    N["rMidLastPred"] = f"{pred['runs'][nR]['r_mid']:.3f}"
    N["EmixRlast"] = pm_paren(runs[nR]["mean"][0], runs[nR]["err"][0], 4)
    N["EmixRlastDev"] = f"{abs(runs[nR]['mean'][0] + 0.5)/runs[nR]['err'][0]:.1f}"
if joint:
    N["jointE"] = pm_paren(joint["E0"], joint["dE0"], 4)
    N["jointChi"] = f"{joint['chi2']:.1f}/{joint['dof']}"
zmax_row = max([r_ for r_ in rows if r_["err"] > 0], key=lambda r_: abs(r_["z"]))
N["zMaxWhat"] = {"r_mid": "$\\langle r\\rangle_{\\rm mid}$", "invr_mid": "$\\langle r^{-1}\\rangle_{\\rm mid}$",
                 "r2_mid": "$\\langle r^2\\rangle_{\\rm mid}$", "E_mix": "$E_{\\rm mix}$", "r_end": "end-bead $r$"}[zmax_row["q"]]
pre_fail = [n for n, H in hist_res.items() if H["p_pre"] < 0.01]
def _desc(n):
    d = {0.5: "1/2", 0.25: "1/4", 0.125: "1/8", 0.0625: "1/16", 0.03125: "1/32"}[runs[n]["params"]["dtau"]]
    return f"{n.split('_')[0]} at $\\dt={d}$"
N["histPreFail"] = " and ".join(_desc(n) for n in pre_fail) if pre_fail else "none"
N["nHistPreFail"] = str(len(pre_fail))
if bratios:
    lo, hi = min(bratios), max(bratios)
    N["blockRange"] = f"{100*max(abs(1-lo), abs(hi-1)):.0f}\\%"
N["histMinP"] = f"{min(H['p'] for H in hist_res.values()):.2f}"
with open(os.path.join(RES, "tables", "numbers.tex"), "w") as fh:
    for k, v in N.items():
        fh.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
print("numbers.tex:", len(N), "macros")
