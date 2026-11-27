# Response to the Gemini results audit, round 1

Written 2026-11-27 by Claude (`claude-opus-5-5`, effort `unknown`) as PI in the project session,
in answer to `corrector-prompt-results-1.md` (Part A: `audit-report-results-1.md`). Verdict
received: ACCEPT-WITH-FIXES, two MINOR findings and one NIT. All three are conceded. F1.1
changes two published p-values by several orders of magnitude, though not the conclusion
drawn from them; F1.2 changes a label and adds two numbers; F1.3 had already been fixed.

The audit ran without code execution and without web access (its header and Passes 3, 5, 6b).
The numerical checks of the sampler, the slice action and the predictions therefore rest on the
Claude audit (`claude-audit-1.md`), which executed code. The two audits agree on everything
both examined, including that the trial-function entry of the budget repeats statistical noise
(Gemini F-g, Claude C1.1).

The auditor seems to have read the bundle as it was before the 14:00 refresh: F1.3 and the
quadrature row of its bias list quote sentences that had already been corrected (Claude audit
C1.2 and C1.3).

---

## F1.1 (MINOR): histogram χ² ignores the constraint and the bin covariance. Conceded.

The finding is correct. The per-chain bin fractions sum to one, so the K residuals are linearly
dependent, and the statistic in `analyze.py` divides each squared residual by its own variance
only. Its mean is still K (it equals the sum of the eigenvalues of the bin correlation matrix,
which is the trace, K), so the χ²_K reference has the right centre, but its tail is wrong
whenever the eigenvalues are unequal. They are very unequal here. The largest eigenvalue is
3.1–3.7 in the radial runs and 8–10 in the energy runs (one is zero, the constraint). A chain
whose path stays compact or extended for a long stretch moves weight between neighbouring bins
together, which correlates them positively. I had not checked this.

What was done (`code/check_hist_cov.py`, output `code/check_hist_cov.out`, run after the
finding): from the same per-chain fractions and the same tail merging, (1) the diagonal
statistic as reported, which reproduces `analyze.out`; (2) its exact null distribution when
the chain fractions are Gaussian with the observed covariance, a weighted sum of χ²₁ variables
with the eigenvalues of the correlation matrix as weights, by 2×10⁶ draws with a fixed seed;
(3) Hotelling's T² on the first K − 1 fractions with the sample covariance of the 64 chains,
referred to F(K − 1, n_c − K + 1). Test (2) treats the estimated covariance as known. Test (3)
does not, and pays for it in power, since it estimates a 19×19 or 20×20 covariance from 64
chains.

Output, verbatim (the columns are the diagonal statistic, its p-value against χ²_K as
published, against its exact null, and Hotelling's T², F and p-value):

```
run                     vs      K   diag chi2  p(chi2_K)  p(exact null)        T2       F  p(Hotelling)
E1_a0.8_dt0.03125       pred   21        12.6      0.922          0.714      32.6    1.14         0.351
E1_a0.8_dt0.03125       exact  21        19.5      0.555          0.413      31.1    1.08         0.397
E1_a0.8_dt0.0625        pred   21        22.1      0.395          0.327      34.4    1.20         0.299
E1_a0.8_dt0.0625        exact  21        58.6   2.06e-05           0.03      34.4    1.20         0.298
E1_a0.8_dt0.125         pred   21        15.9      0.774          0.585      36.5    1.28         0.245
E1_a0.8_dt0.125         exact  21       187.0   1.29e-28        2.5e-06     114.9    4.01      5.97e-05
E1_a0.8_dt0.25          pred   21        12.6      0.923           0.73      31.8    1.11         0.372
E1_a0.8_dt0.25          exact  21       445.8    2.9e-81              0     190.4    6.65      8.89e-08
E1_a0.8_dt0.5           pred   21         7.4      0.997          0.932      15.3    0.53         0.935
E1_a0.8_dt0.5           exact  21      1011.5  9.83e-201              0     360.6   12.59      3.15e-12
R_a0.8_dt0.0625_T32     pred   20        10.7      0.953          0.911      10.9    0.41         0.982
R_a0.8_dt0.0625_T32     exact  20        19.5      0.488          0.455      15.3    0.58         0.903
R_a0.8_dt0.125_T32      pred   20        17.6      0.616          0.569      25.9    0.97         0.506
R_a0.8_dt0.125_T32      exact  20        86.8   2.66e-10          3e-06      55.1    2.07         0.023
R_a0.8_dt0.25_T32       pred   20        19.3      0.499          0.467      23.7    0.89         0.595
R_a0.8_dt0.25_T32       exact  20       317.5   2.17e-55              0     134.6    5.06      3.99e-06
```

(A p-value printed as 0 is below 5×10⁻⁷, the resolution of 2×10⁶ draws.)

What it changes:

- Against the finite-Δτ predictions every run still passes: smallest p = 0.33 by the exact null,
  0.24 by Hotelling. The statement that the sampler samples its own distribution stands.
- Against the exact 4r²e^{−2r} at Δτ = 1/8 (the radial run in Fig. 3), the published
  p = 2.7×10⁻¹⁰ was overstated. The exact null gives 3×10⁻⁶ and Hotelling 0.023. The claim that
  this distribution is measurably not the exact one stands, but its strongest support is now the
  one-dimensional test the article already reported: ⟨r⟩_mid = 1.515(3), 5.1 standard errors
  from 3/2 and in agreement with the prediction 1.514. The article now says so.
- At Δτ = 1/16 nothing changes qualitatively (against the exact density p = 0.45, 0.90).

Changes: `code/check_hist_cov.py` and `.out`; `results/hist_cov.json`;
`results/tables/numbers_hist.tex`, which the article inputs after `numbers.tex` and which
replaces the histogram p-values there; article Sec. 5, "Radial density", rewritten to give the
diagonal statistic with its exact null and Hotelling's T² in brackets, plus a note on the
merged-tail sentence that the reference distribution was changed after this audit.
`analyze.py` and `analyze.out` are left as they were, as the record of the tests that were
actually run. The pre-registered test (bins with at least 10 expected counts) used the same
diagonal statistic. Its record, that it failed for two runs through sparse tail bins, is
unchanged.

## F1.2 (MINOR): the primitive control averages the uncut local energy. Conceded; text fix.

Correct. For C-c both `pigs.local_energy` and `predict_all.prim_pred` use
−α²/2 + (α − 1)/r, not the local energy of H_η, −α²/2 + α/r − 1/max(r, η). The two differ by
1/r − 1/η for r < η. The sampler-against-prediction test stays valid, since both sides average
the same function under the same end-bead distribution, but the quantity in Table 1's
primitive rows is not the mixed energy of H_η. The difference is not small
(`code/check_primitive_EL.py`, output verbatim):

```
run                    eta   dtau    T  alpha    <E_L> (as run)    <E_L,eta>       diff    m=24: <E_L,eta>
Cc_prim_eta0.3         0.3   0.25  8.0    0.8         -0.493145    -0.464615  +2.85e-02          -0.464615
Cc_prim_eta0.1         0.1   0.25  8.0    0.8         -0.510304    -0.500939  +9.36e-03          -0.500939
```

The "as run" column reproduces `predictions.json`, and the m = 24 column shows the grid is
converged. I took the second option the finding offers: the article now says that both sides
average the Coulomb local energy, so these rows compare sampled end-bead distributions, and it
gives the mixed energy of the cut Hamiltonian from the same prediction (−0.4646, −0.5009). The
Table 1 caption says the same. The sampler was not rerun with E_L,η, because the raw files keep
block averages, not bead positions, and a rerun would also break the montecarlo package's
bit-for-bit regression fixture for C-c late on the deadline day. The article's divergence
statement uses the eigenvalue energy −ln λ₀/Δτ, which does not involve E_L, and is unaffected;
the sentence now names it as the eigenvalue energy. The package docstring
(`montecarlo/hydrogen_pigs/trial.py`) already said that the Coulomb E_L is used in this
control; it now points to the new script.

## F1.3 (NIT): wording of the Table II limit. Conceded; already fixed.

The same correction was made earlier today as Claude audit C1.3, before this report arrived.
Current text, Sec. 6: "The derivative estimator is what −∂ ln Ẑ_m/∂β, taken at fixed m, tends
to as m → ∞ at fixed τ; it is evaluated here for the s-wave operator because Ẑ_m itself is
infinite." `protocol.md` §9 carries a dated correction of wording.

## Frozen list

Accepted as given. None of the changes above touches a frozen item. The edit to `trial.py`
is a docstring.

## Other changes made at the same time

- The article's count of package tests is now 71 (a test at the slice-action grading threshold
  was added for Claude audit C1.2).
- The AI-assistance paragraph now names both audits and says this one ran without code
  execution.
- The article is still five pages.
