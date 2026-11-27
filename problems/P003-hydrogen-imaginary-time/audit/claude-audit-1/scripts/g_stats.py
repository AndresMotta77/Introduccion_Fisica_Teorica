"""Priority (e): statistics and error budget, recomputed from results/raw/*.npz with the auditor's
own code (numpy weighted least squares, no reuse of analyze.py).
 1. means / chain-mean errors vs analyze.out; blocking of the MIDDLE-bead observables (analyze.py
    checks only the energy); integrated autocorrelation time in sweeps; warm-up drift (first 10% of
    blocks vs rest).
 2. the three extrapolation fits, acceptance rule, central rule, budget, quadrature total.
 3. trend of the E1 residuals (MC - prediction) with dtau; same fit applied to the residuals.
 4. coverage of the quoted budget: toy replications (prediction + Gaussian noise with the
    reported errors) pushed through the same pipeline.
Run: python g_stats.py  (< 1 min)"""
import glob, json, os, math
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2
RES = "/home/claude/p003/results"
pred = json.load(open(f"{RES}/predictions.json"))["runs"]
runs = {}
for f in sorted(glob.glob(f"{RES}/raw/*.npz")):
    d = np.load(f); n = os.path.basename(f)[:-4]
    runs[n] = dict(o=d["outs"], h=d["hists"], p=json.loads(str(d["params"])))
QN = ["E_mix", "r_end", "r_mid", "invr_mid", "r2_mid"]
print("1. middle-bead statistics: blocking ratio (plateau / chain-mean error), tau_int (sweeps), warm-up drift z")
for n, R in runs.items():
    o = R["o"]; nc, nb, _ = o.shape; bs = R["p"]["bsize"]
    if nc < 32 or n.startswith("Cb"): continue
    out = []
    for q in (0, 2, 3):
        cm = o[:, :, q].mean(axis=1); err = cm.std(ddof=1)/math.sqrt(nc)
        L, pl = 1, []
        while nb//L >= 8:
            k = nb//L; bl = o[:, :k*L, q].reshape(nc, k, L).mean(axis=2)
            pl.append(math.sqrt(bl.var(ddof=1)/(nc*k))); L *= 2
        tau = 0.5*bs*nb*cm.var(ddof=1)/o[:, :, q].var(ddof=1)     # 2 tau_int ~ var(chain mean)*N/var(sample)
        k10 = max(1, nb//10)
        first = o[:, :k10, q].mean(axis=1); rest = o[:, k10:, q].mean(axis=1)
        dz = (first - rest).mean()/((first - rest).std(ddof=1)/math.sqrt(nc))
        out.append(f"{QN[q]}: ratio {max(pl[-3:])/err:.2f} tau_blk~{tau:.0f} drift z {dz:+.1f}")
    print(f"  {n:<24}" + " | ".join(out))

def wls(x, y, s, model):
    if model == "p=1":
        X = np.vstack([np.ones_like(x), x]).T
    elif model == "p=1,2":
        X = np.vstack([np.ones_like(x), x, x*x]).T
    if model in ("p=1", "p=1,2"):
        Wt = 1/s; beta, *_ = np.linalg.lstsq(X*Wt[:, None], y*Wt, rcond=None)
        cov = np.linalg.inv((X*Wt[:, None]**2).T @ X)
        c2 = float(np.sum(((y - X @ beta)/s)**2))
        return beta, np.sqrt(np.diag(cov)), c2, len(x) - X.shape[1]
    f = lambda b: (y - (b[0] + b[1]*x**b[2]))/s
    r = least_squares(f, [-0.5, 0.01, 1.0])
    J = r.jac; cov = np.linalg.inv(J.T @ J)
    return r.x, np.sqrt(np.diag(cov)), float(np.sum(r.fun**2)), len(x) - 3

def pipeline(x, y, s, y2=None, s2=None, x2=None):
    F = {}
    for m in ("p=1", "p=1,2", "p free"):
        b, e, c2, dof = wls(x, y, s, m)
        b2, *_ = wls(x[1:], y[1:], s[1:], m)
        F[m] = dict(E0=b[0], dE0=e[0], c2=c2, dof=dof, p=chi2.sf(c2, dof), drop=b2[0] - b[0], b=b, e=e)
        F[m]["acc"] = F[m]["p"] > 0.05 and abs(F[m]["drop"]) < e[0]
    acc = [m for m in ("p=1", "p=1,2", "p free") if F[m]["acc"]]
    cen = acc[0] if acc else "p=1"
    spread = max([abs(F[m]["E0"] - F[cen]["E0"]) for m in acc if m != cen] + [0.0])
    extrap = math.hypot(spread, F[cen]["drop"])
    trial = 0.0
    if y2 is not None:
        b2, *_ = wls(x2, y2, s2, cen if cen != "p free" else "p=1")
        trial = abs(F[cen]["E0"] - b2[0])
    return F, cen, dict(stat=F[cen]["dE0"], extrap=extrap, trial=trial)

def sweep(prefix):
    ns = sorted([n for n in runs if n.startswith(prefix)], key=lambda n: -runs[n]["p"]["dtau"])
    x = np.array([runs[n]["p"]["dtau"] for n in ns])
    cm = [runs[n]["o"][:, :, 0].mean(axis=1) for n in ns]
    y = np.array([c.mean() for c in cm]); s = np.array([c.std(ddof=1)/math.sqrt(len(c)) for c in cm])
    yp = np.array([pred[n]["E_mix"] for n in ns]); pinf = np.array([pred[n]["E_mix_inf"] for n in ns])
    return ns, x, y, s, yp, pinf

print("\n2. fits and budget (auditor's WLS)")
n1, x1, y1, s1, p1, i1 = sweep("E1_"); n2, x2, y2, s2, p2, i2 = sweep("E2_")
F, cen, B = pipeline(x1, y1, s1, y2, s2, x2)
for m, f in F.items():
    print(f"  E1 {m:<7} E0 = {f['E0']:.6f} +- {f['dE0']:.1e}  chi2/dof {f['c2']:.2f}/{f['dof']} p {f['p']:.2f} drop {f['drop']:+.1e} "
          f"{'ACC' if f['acc'] else 'rej'}" + (f"  exponent {f['b'][2]:.2f}+-{f['e'][2]:.2f}" if m == "p free" else ""))
F2, cen2, _ = pipeline(x2, y2, s2)
for m, f in F2.items():
    print(f"  E2 {m:<7} E0 = {f['E0']:.6f} +- {f['dE0']:.1e}  chi2/dof {f['c2']:.2f}/{f['dof']} p {f['p']:.2f} drop {f['drop']:+.1e} {'ACC' if f['acc'] else 'rej'}")
proj = float(np.max(np.abs(p1 - i1)))
tot = math.sqrt(B["stat"]**2 + B["extrap"]**2 + proj**2 + 1e-12 + B["trial"]**2)
print(f"  central {cen}: E0 {F[cen]['E0']:.6f}; stat {B['stat']:.2e} extrap {B['extrap']:.2e} proj {proj:.2e} trial {B['trial']:.2e} total {tot:.2e}")
print(f"  rounded-entry check: sqrt(4.8^2+14.5^2+0.2^2+16.0^2) = {math.sqrt(4.8**2+14.5**2+0.2**2+16.0**2):.2f} (table prints 22.2)")
comb = math.hypot(F["p=1,2"]["dE0"], F2["p=1,2"]["dE0"])
print(f"  E1-E2 (p=1,2): {F['p=1,2']['E0']-F2['p=1,2']['E0']:+.2e}, combined stat sigma {comb:.2e}: the trial entry is "
      f"{abs(F['p=1,2']['E0']-F2['p=1,2']['E0'])/comb:.2f} sigma of pure noise")

print("\n3. E1 residuals MC - prediction")
res1 = y1 - p1; res2 = y2 - p2
print("  E1 dtau:", x1.tolist(), " residual/sigma:", np.round(res1/s1, 2).tolist())
print("  E2 dtau:", x2.tolist(), " residual/sigma:", np.round(res2/s2, 2).tolist())
for lab, x, r, s in (("E1", x1, res1, s1), ("E2", x2, res2, s2)):
    b, e, c2, dof = wls(x, r, s, "p=1,2")
    bl, el, c2l, dofl = wls(x, r, s, "p=1")
    print(f"  {lab}: p=1,2 fit of residuals -> intercept {b[0]:+.2e} +- {e[0]:.1e} ({b[0]/e[0]:+.2f} sigma); "
          f"linear-trend slope {bl[1]:+.2e} +- {el[1]:.1e} ({bl[1]/el[1]:+.2f} sigma); chi2 of residuals {np.sum((r/s)**2):.2f}/{len(r)}")
Fp, *_ = pipeline(x1, p1, s1)
print(f"  same p=1,2 fit on the noise-free predictions: {Fp['p=1,2']['E0']:.6f}; MC central minus that: "
      f"{F[cen]['E0']-Fp['p=1,2']['E0']:+.2e} = {(F[cen]['E0']-Fp['p=1,2']['E0'])/F[cen]['dE0']:+.2f} stat sigma")
print(f"  MC central vs exact -1/2 in units of the stat error alone: {(F[cen]['E0']+0.5)/F[cen]['dE0']:+.2f}")

print("\n4. coverage of the quoted budget (toy: noise-free predictions + N(0, reported sigma), same pipeline)")
rng = np.random.default_rng(1)
dev, tots, cens, statonly = [], [], [], []
for k in range(2000):
    yy1 = p1 + rng.normal(size=len(p1))*s1; yy2 = p2 + rng.normal(size=len(p2))*s2
    try:
        Fk, ck, Bk = pipeline(x1, yy1, s1, yy2, s2, x2)
    except Exception:
        continue
    t = math.sqrt(Bk["stat"]**2 + Bk["extrap"]**2 + proj**2 + Bk["trial"]**2)
    dev.append(Fk[ck]["E0"] + 0.5); tots.append(t); cens.append(ck); statonly.append(Bk["stat"])
dev = np.array(dev); tots = np.array(tots); statonly = np.array(statonly)
print(f"  {len(dev)} replications; central model frequencies: " +
      ", ".join(f"{m}: {cens.count(m)/len(cens):.2f}" for m in ("p=1", "p=1,2", "p free")))
print(f"  sd of (E0 - exact) = {dev.std():.2e}, mean = {dev.mean():+.2e}; median quoted total = {np.median(tots):.2e} "
      f"(ratio {np.median(tots)/dev.std():.1f}); |E0+1/2| < total in {np.mean(np.abs(dev) < tots):.3f} of cases (nominal 0.683)")
print(f"  with the stat entry alone: coverage {np.mean(np.abs(dev) < statonly):.3f}")
cens = np.array(cens)
q16, q50, q84 = np.percentile(dev, [16, 50, 84])
print(f"  robust: 16/50/84 percentiles of E0+1/2 = {q16:+.2e} / {q50:+.2e} / {q84:+.2e} (half-width {0.5*(q84-q16):.2e}); median quoted total {np.median(tots):.2e}")
sel = cens == "p=1,2"
print(f"  replications whose central model is p=1,2 (as in the real data): {sel.sum()}; median quoted total {np.median(tots[sel]):.2e}; "
      f"68% half-width of E0+1/2 {0.5*np.diff(np.percentile(dev[sel], [16, 84]))[0]:.2e}; coverage of the total {np.mean(np.abs(dev[sel]) < tots[sel]):.3f}, of stat alone {np.mean(np.abs(dev[sel]) < statonly[sel]):.3f}")
