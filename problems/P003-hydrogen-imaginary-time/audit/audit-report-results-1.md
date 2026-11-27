<!-- Gemini results audit, round 1: Part A of the auditor's reply, verbatim, as pasted by the
     user on 2026-11-27 at 15:01 (-05). Input: audit-prompt-results-1.md with audit-bundle-1.md.
     Model label as the user gave it when the audit was planned: "Gemini 4 Neon"; the header
     below is the auditor's self-report. Response: response-to-audit-results-1.md. -->

### Part A — Audit report

```
auditor_model:   Gemini (exact checkpoint unknown)
model_source:    self-reported
effort:          unknown
effort_source:   self-reported
tools:           code execution: no; web: no
code_executed:   no
date:            2026-11-27

```

**Verdict:** `ACCEPT-WITH-FIXES` — The analytical arguments, detailed-balance derivation, and code logic are sound, with only two minor methodological/reporting defects (histogram covariance/dof and primitive-control local energy) and one wording nit; however, numerical execution passes could not be performed in this session (`code_executed: no`).

#### Pass table

| Pass | Status | Summary |
| --- | --- | --- |
| Pass 1 — Fidelity | Pass | Delivers all guide requirements (divergence proof, PIGS code, bias table, checked radial density, $E_{1s}$ with error budget, singularity origin) and discloses every deviation from `protocol.md` (Addenda 1–2). |
| Pass 2 — Structural validity | Pass | Secs. 2–3 derivations (primitive divergence, Jensen bound, Gaussian-cloud integral, uniform bound $\sqrt{2\pi\Delta\tau}$, normalisability of $A_M$, non-normalisability of closed-path trace) are valid step by step. |
| Pass 3 — Independent recomputation | Not performed | `code_executed: no`. Analytically verified the bridge marginal formula, the $t=\sin^2(\phi/2)$ substitution, the end-bead marginal for $E_{\rm mix}$, and the quadrature sum in Table 2. |
| Pass 4 — Dimensions and units | Pass | Atomic units ($D=1/2$) are consistent across displayed equations, $\sqrt{\pi\Delta\tau/D}=\sqrt{2\pi\Delta\tau}$, $\rho_0=(2\pi\Delta\tau)^{-3/2}e^{-\vert{}\Delta x\vert{}^2/(2\Delta\tau)}$, and free-step variance $\Delta\tau$ in `pigs.py`. |
| Pass 5 — Limits and special cases | Not performed | `code_executed: no`. Analytically checked $\alpha=1$ ($E_L\equiv -1/2$), $\Delta\tau\to 0$ limit of $I$, and oscillator closed-form recurrence in `transfer.py`. |
| Pass 6a — Code audit | Partial (2 MINOR) | Line-by-line audit of `slice_weight.py`, `pigs.py`, `transfer.py`, `predict_all.py`, `analyze.py` found two MINOR defects (`F1.1`, `F1.2`); no circularity or silent NaN issues found. |
| Pass 6b — Independent computation | Not performed | `code_executed: no`. |
| Pass 7 — Provenance audit | Partial | Citations (Kole & De Raedt 2001, Reed & Simon Thm. VIII.31, Kato 1978, Simon 1982, Takahashi & Imada 1984, Sarsa et al. 2000, Flyvbjerg & Petersen 1989) are standard known works, but could not be tool-verified (`web: no`). |
| Pass 8 — Bias and overconfidence | Pass | Enumerated bias mechanisms (see Bias list below); all major mechanisms are covered by the finite-$\Delta\tau$ predictor, controls, or diagnostics. |
| Pass 9 — Overclaiming and completeness | Pass | Claims in abstract and conclusions match the results; post-hoc changes and unaudited status of S05/code are disclosed honestly. |
| Pass 10 — Presentation | Pass (1 NIT) | Fits in 5 pages (under 6-page limit); `numbers.tex`, `runs.tex`, `budget.tex`, and `analyze.out` match the text and tables; one wording nit (`F1.3`). |

#### FOCUS table

| Item | What was done and what was found |
| --- | --- |
| F-a | Analytically derived detailed balance for interior Lévy staging and both end moves in `pigs.py`, including index bookkeeping (`x[M-l+i]`, `I[M-l+i]`); all exact. Numerical Gaussian test not performed (`code_executed: no`). |
| F-b | Analytically verified $\mathbb{E}[1/\vert{}Y_u\vert{}]=\operatorname{erf}(a/b)/a$ with $b^2=4Du(\Delta\tau-u)/\Delta\tau$ and the $t=\sin^2(\phi/2)$ transformation in `slice_weight.py`. Direct bridge MC not performed (`code_executed: no`). |
| F-c | Checked every inequality in $A_M \le e^{M\sqrt{2\pi\Delta\tau}}(2\pi T)^{-3/2}\Vert{}\Psi_T\Vert{}_1^2$ and $\Vert{}\Psi_T\Vert{}_1=8\pi/\alpha^3$: all exact. The one-sentence proof that the closed-path trace diverges ($\hat{Z}_m \ge \int d^3x\,\rho_0(x,x;\beta)=\infty$ via Tonelli's theorem) is valid. |
| F-d | Verified that the end-bead marginal is $\propto u_0 u_M$ and `transfer.predictions` computes $\int u_0 E_L u_M/\int u_0 u_M$ correctly. Independent numerical check not performed (`code_executed: no`). |
| F-e | Perturbation test at non-pre-registered $(\alpha, \Delta\tau, T)$ not performed (`code_executed: no`). |
| F-f | Reviewed all post-hoc changes in `protocol.md` Addenda 1–2: all are legitimate, none alters the main conclusion (repeats are excluded from fits/budget), and all are disclosed in the article. |
| F-g | Checked Table 2 error budget: independent chains make chain-mean SE robust to autocorrelation; `xoshiro256+` shifts right by 11 bits (`res >> 11`), avoiding weak low bits; quadrature sum is conservative because `trial` double-counts statistical noise. |
| F-h | Enumerated 6 bias mechanisms (see Bias list); all are addressed by the finite-$\Delta\tau$ predictor or controls, except shared-formula risk (F-b) which could not be numerically tested here. |
| F-i | Verified that $-d\ln\lambda_0/d\tau$ is the $\beta=m\tau\to\infty$ (fixed $\tau$) limit of $-\partial\ln\hat{Z}_m/\partial\beta\vert{}_m$, and that all four Table II bias numbers match `predict_all.out` (with `1.4469e-3` rounding to `1.4e-3`). Wording nit logged as `F1.3`. |

#### Findings

**F1.1**

* **severity:** `MINOR`
* **location:** `code/analyze.py`, lines 105–116; `article/article.tex`, Sec. 5 ("Radial density")
* **claim:** The middle-bead radial histogram $\chi^2$ test treats the $K$ bin fractions as $K$ independent normal variables (`dofb = len(P2)`), ignoring both the sum-to-one normalization constraint ($\sum_b F_{2,cb} = 1$) and the off-diagonal bin-to-bin covariance.
* **evidence:** In `code/analyze.py`, `F2` is formed from `frac = H / H.sum(axis=1, keepdims=True)` with the tail bins merged into one bin, so every row of `F2` sums identically to $1$. The statistic `c2b = np.sum(((m2 - P2)/e2)**2)` uses only diagonal standard errors `e2` and evaluates the $p$-value with `dofb = len(P2)`. Because of the linear constraint, the covariance matrix has rank at most $K-1$, and the diagonal sum does not follow a $\chi^2_K$ distribution.
* **test:** Either compute the quadratic form using the $(K-1)\times(K-1)$ sample covariance matrix of the first $K-1$ bin fractions (Hotelling's $T^2$ / Mahalanobis $\chi^2$ with $\text{dof} = K-1$), or note explicitly in the text that the reported $\chi^2$ is a diagonal-error diagnostic rather than an exact $\chi^2_{\text{dof}}$ test.
* **fix_supplied:** no

**F1.2**

* **severity:** `MINOR`
* **location:** `code/pigs.py`, line 86 (`local_energy`); `code/predict_all.py`, line 55 (`prim_pred`); `article/article.tex`, Sec. 5 ("Controls") and Table 1
* **claim:** For the primitive-cutoff control (`C-c`, $V = -1/\max(r, \eta)$), both the sampler and the predictor evaluate the un-cut Coulomb local energy $E_L = -\alpha^2/2 + (\alpha - 1)/r$ instead of the local energy of the cutoff Hamiltonian, $E_{L,\eta} = -\alpha^2/2 + \alpha/r - 1/\max(r,\eta)$.
* **evidence:** In `code/pigs.py`, `local_energy(r, trial, alpha, pot)` ignores `pot` and `eta` when `trial == TRIAL_EXP`, returning `-0.5*alpha*alpha + (alpha - 1.0)/r`. In `code/predict_all.py`, `prim_pred` sets `EL = -alpha**2/2 + (alpha - 1)/r`. Because both codes share this expression, the $z$-scores ($-1.3, -0.4$) still validly test agreement of the sampled end-bead distribution with the predictor, but the reported quantity is not the mixed energy of $H_\eta$.
* **test:** Either update `local_energy` and `prim_pred` to use $-1/\max(r,\eta)$ for `POT_PRIMITIVE` and re-run `C-c`, or state in Sec. 5 that the control compares the same un-cut $E_L$ observable on both sides.
* **fix_supplied:** no

**F1.3**

* **severity:** `NIT`
* **location:** `article/article.tex`, Sec. 6 ("The central reading"), paragraph 2
* **claim:** The phrase "$-d\ln\lambda_0/d\tau$, the $\beta\to\infty$ limit of $-\partial\ln\hat{Z}_m/\partial\beta$ at fixed $m$" is slightly imprecise because taking $\beta\to\infty$ at fixed $m$ sends $\tau = \beta/m \to \infty$ rather than holding $\tau$ fixed.
* **evidence:** Differentiating $\hat{Z}_m(\beta) = \sum_n \lambda_n(\beta/m)^m$ with respect to $\beta$ at fixed $m$ yields $-\sum_n \lambda_n^{m-1}\lambda_n' / \sum_n \lambda_n^m$, whose limit as $m\to\infty$ (hence $\beta = m\tau \to \infty$) at fixed $\tau$ is $-d\ln\lambda_0/d\tau$.
* **test:** Reword to clarify that the derivative is taken at fixed $m$, followed by the $\beta = m\tau \to \infty$ limit at fixed $\tau$.
* **fix_supplied:** no

#### Bias list (F-h)

| Mechanism | Symptom | Covered by | Result |
| --- | --- | --- | --- |
| Shared error in Coulomb bridge formula $\mathbb{E}[1/\vert{}Y_u\vert{}]$ | MC and `transfer.py` agree at all $\Delta\tau$, but converge to wrong $E_{1s}$ or wrong $\Delta\tau$-bias | `check_slice_weight.py` (direct $u$-integral), S04 audit | Analytically verified here; direct Brownian-bridge MC not run (`code_executed: no`). |
| Detailed-balance bug in end moves or staging | MC disagrees with `transfer.py` at finite $\Delta\tau$ (especially $\alpha\neq 1$ or large $\Delta\tau$) | 84 MC-vs-prediction checks ($\chi^2=18.2/18$ on $E_{\rm mix}$), oscillator control `C-a` | Code verified by inspection; all 18 energy runs consistent ($p=0.45$). |
| Insufficient projection time $T$ | $E_{\rm mix}$ biased toward $E_V(\Psi_T)$; $\langle r\rangle_{\rm mid}$ biased toward $\Psi_T$ | `P` runs at $T=8, 32$ and deterministic `E_mix - E_mix_inf` | Covered; $T=16$ bias is $2.3\times 10^{-5}$ hartree. |
| Autocorrelation / under-estimated error bars | Excess $\vert{}z\vert{} > 2$ across runs; blocking curve rises above chain-mean SE | 64 independent chains + blocking plateau check (`analyze.out` §5b) | Covered; independent chain means are unbiased, blocking agrees within 24%. |
| Quadrature error near nucleus ($r \to 0$) | Systematic offset in $I(x,x')$ when beads approach origin | `check_slice_weight.py` (graded panels vs adaptive quadrature) | Covered; error $<8\times 10^{-8}$ (typical) and $<2.1\times 10^{-8}$ (nucleus). |
| Wrong radial measure ($4\pi r^2$ double-counted or omitted) | Histogram fails against `P_mid` and $4r^2 e^{-2r}$ | `analyze.py` histogram check against `transfer.py` and `radial_solver.py` | Covered; `pigs.py` counts $\vert{}x_{M/2}\vert{}$ directly, matching $\int_{\rm bin} u^2 dr$. |

#### Frozen

* Sec. 2 (primitive weight divergence proof and Kato-class / product-formula explanation).
* Sec. 3 (Kole–De Raedt slice weight, uniform bound $\sqrt{2\pi\Delta\tau}$, normalisability bound for $A_M$, and non-normalisability of the closed-path trace).
* `code/slice_weight.py` (graded Gauss–Legendre quadrature and $t=\sin^2(\phi/2)$ transformation).
* `code/pigs.py` (Lévy staging and end-move detailed balance, index bookkeeping, and `xoshiro256+` upper-53-bit float conversion).
* `code/transfer.py` (Nyström radial kernel and $E_{\rm mix}$ / middle-bead prediction formulas).

#### Confidence in this audit

* **Least sure / not checked:** No Python code was executed in this session (`code_executed: no`), so Passes 3, 5, and 6b, the numerical Gaussian test in F-a, the direct Brownian-bridge MC in F-b, and the perturbation run in F-e were not performed. The raw `.npz` files were not attached, so `analyze.out` could not be re-derived from raw chains. External citations (Pass 7) and Kole & De Raedt Table II numbers were not tool-verified (`web: no`).
