"""
check_hist_cov.py -- response to Gemini results audit, finding F1.1 (post hoc, 2026-11-27).

The histogram test in analyze.py (tail-merged version) sums ((mean fraction - P)/se)^2 over
the K bins with diagonal errors and refers it to chi^2 with K degrees of freedom. The K
fractions of each chain sum to one, so the K residuals are linearly dependent, and the bins
are correlated. This script recomputes, from the same per-chain fractions F2 that
analyze.py builds:

  (1) the diagonal statistic as reported (to check that the reconstruction matches);
  (2) the exact null distribution of that diagonal statistic when the chain fractions are
      Gaussian with the observed covariance: a weighted sum of chi^2_1 variables with
      weights equal to the eigenvalues of the K x K correlation matrix (one of them zero);
      p-value from 2e6 draws (seed fixed);
  (3) Hotelling's T^2 on the first K-1 fractions with the sample covariance of the n_c chain
      fractions: T^2 = n_c d^T S^{-1} d, and (n_c - p) T^2 / (p (n_c - 1)) ~ F(p, n_c - p),
      p = K - 1. This uses the full covariance and the constraint, at the price of
      estimating a p x p covariance from n_c = 64 chains, which lowers its power.

Each is computed against the finite-dtau prediction and against the exact 4 r^2 e^{-2r}.
What this would catch: a p-value in the article that is wrong because of the constraint or
the correlations. What it would not catch: an error in the per-chain fractions themselves
(they are read from the same raw files) or in the predictions.

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1.
"""
import json, os, glob
import numpy as np
from scipy.stats import chi2 as chi2dist, f as fdist

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
pred = json.load(open(os.path.join(RES, "predictions.json")))
ref = json.load(open(os.path.join(RES, "radial_reference.json")))
Pex = np.array(ref["P_bin"] + [1.0 - float(np.sum(ref["P_bin"]))])
rng = np.random.default_rng(20261127)
NDRAW = 2_000_000

out = {}
print(f"{'run':<24}{'vs':<6}{'K':>3}  {'diag chi2':>10} {'p(chi2_K)':>10} {'p(exact null)':>14}"
      f"  {'T2':>8} {'F':>7} {'p(Hotelling)':>13}")
for f in sorted(glob.glob(os.path.join(RES, "raw", "*.npz"))):
    name = os.path.basename(f)[:-4]
    if not (name.startswith("R_") or name.startswith("E1_")):
        continue
    d = np.load(f, allow_pickle=False)
    H = d["hists"]; nc = H.shape[0]
    frac = H/H.sum(axis=1, keepdims=True)
    Ppred = np.array(pred["runs"][name]["P_mid"])
    Ntot = H.sum()
    keep = Ppred*Ntot/nc >= 20                       # same merging rule as analyze.py
    F2 = np.hstack([frac[:, keep], frac[:, ~keep].sum(axis=1, keepdims=True)])
    m2 = F2.mean(axis=0); e2 = F2.std(axis=0, ddof=1)/np.sqrt(nc)
    K = F2.shape[1]
    C = np.cov(F2, rowvar=False, ddof=1)/nc          # covariance of the mean fractions
    Rm = C/np.outer(e2, e2)                          # correlation matrix (rank K-1)
    lam = np.clip(np.linalg.eigvalsh(Rm), 0, None)
    out[name] = {"K": K, "nc": nc, "eig_min": float(lam.min()), "eig_max": float(lam.max())}
    for label, P in (("pred", np.append(Ppred[keep], Ppred[~keep].sum())),
                     ("exact", np.append(Pex[keep], Pex[~keep].sum()))):
        r = m2 - P
        c2 = float(np.sum((r/e2)**2))
        p_naive = float(chi2dist.sf(c2, K))
        # exact null of the diagonal statistic: sum_i lam_i z_i^2, drawn in chunks
        cnt = 0
        for _ in range(NDRAW//200_000):
            z = rng.standard_normal((200_000, K))
            cnt += int(np.sum((z**2) @ lam >= c2))
        p_null = cnt/NDRAW
        # Hotelling T^2 on the first K-1 components
        p_dim = K - 1
        dd = r[:p_dim]
        S = np.cov(F2[:, :p_dim], rowvar=False, ddof=1)
        T2 = float(nc*dd @ np.linalg.solve(S, dd))
        Fs = (nc - p_dim)*T2/(p_dim*(nc - 1))
        p_hot = float(fdist.sf(Fs, p_dim, nc - p_dim))
        out[name][label] = dict(chi2_diag=c2, p_chi2K=p_naive, p_exact_null=p_null,
                                T2=T2, F=Fs, p_hotelling=p_hot, dof_hotelling=[p_dim, nc - p_dim])
        print(f"{name:<24}{label:<6}{K:>3}  {c2:10.1f} {p_naive:10.3g} {p_null:14.3g}"
              f"  {T2:8.1f} {Fs:7.2f} {p_hot:13.3g}")
    print(f"{'':<24}correlation-matrix eigenvalues: min {lam.min():.2e}, max {lam.max():.2f}, "
          f"sum {lam.sum():.2f} (= K)")

json.dump(out, open(os.path.join(RES, "hist_cov.json"), "w"), indent=1)
print("\nwritten ../results/hist_cov.json")


# ---------------------------------------------------------------- macros for the article
def pfmt(p):
    if p == 0:
        return f"<{1/NDRAW:.0e}".replace("e-0", "\\times10^{-").replace("e-", "\\times10^{-") + "}"
    if p < 1e-3:
        m, e = f"{p:.0e}".split("e")
        return f"{int(m)}\\times10^{{{int(e)}}}"
    if p < 0.1:
        return f"{p:.2g}"
    return f"{p:.2f}"

R8, R16 = out["R_a0.8_dt0.125_T32"], out["R_a0.8_dt0.0625_T32"]
min_null = min(v["pred"]["p_exact_null"] for v in out.values())
min_hot = min(v["pred"]["p_hotelling"] for v in out.values())
eig_R = R8["eig_max"]
eig_E = [v["eig_max"] for k, v in out.items() if k.startswith("E1_")]
mac = {
    "histP": pfmt(R8["pred"]["p_exact_null"]), "histPHot": pfmt(R8["pred"]["p_hotelling"]),
    "histPX": pfmt(R8["exact"]["p_exact_null"]), "histPXHot": pfmt(R8["exact"]["p_hotelling"]),
    "histChiS": f"{R8['pred']['chi2_diag']:.1f}", "histChiXS": f"{R8['exact']['chi2_diag']:.0f}",
    "histK": f"{R8['K']}",
    "histPsixteen": pfmt(R16["pred"]["p_exact_null"]), "histPXsixteen": pfmt(R16["exact"]["p_exact_null"]),
    "histMinP": pfmt(min_null), "histMinPHot": pfmt(min_hot),
    "histEigR": f"{eig_R:.1f}", "histEigE": f"{min(eig_E):.0f}--{max(eig_E):.0f}",
}
with open(os.path.join(RES, "tables", "numbers_hist.tex"), "w") as fh:
    fh.write("% written by code/check_hist_cov.py (Gemini audit F1.1); overrides the diagonal-chi2_K\n"
             "% p-values of numbers.tex with the exact null of the same statistic\n")
    for k, v in mac.items():
        fh.write(f"\\providecommand{{\\{k}}}{{}}\\renewcommand{{\\{k}}}{{{v}}}\n")
print("written ../results/tables/numbers_hist.tex")
for k, v in mac.items():
    print(f"  {k} = {v}")
