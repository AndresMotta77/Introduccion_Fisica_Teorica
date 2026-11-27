<!-- Gemini results audit, round 1: Part B of the auditor's reply (the corrector prompt),
     verbatim, as pasted by the user on 2026-11-27. Answered by Claude as PI in the project
     session: response-to-audit-results-1.md. -->

### Part B — Corrector prompt

Round 1 verdict: `ACCEPT-WITH-FIXES`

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

#### Frozen

Do not rewrite these. If you believe one is wrong, raise it as a rebuttal rather than editing it.

* Sec. 2 (primitive weight divergence proof and Kato-class / product-formula explanation).
* Sec. 3 (Kole–De Raedt slice weight, uniform bound $\sqrt{2\pi\Delta\tau}$, normalisability bound for $A_M$, and non-normalisability of the closed-path trace).
* `code/slice_weight.py` (graded Gauss–Legendre quadrature and $t=\sin^2(\phi/2)$ transformation).
* `code/pigs.py` (Lévy staging and end-move detailed balance, index bookkeeping, and `xoshiro256+` upper-53-bit float conversion).
* `code/transfer.py` (Nyström radial kernel and $E_{\rm mix}$ / middle-bead prediction formulas).

> If you believe a finding is mistaken, do not comply with it. Under that finding's id, write a
> rebuttal with an argument or a computation. A point you concede and a point you contest must be
> visibly different in your reply. Agreeing with a wrong finding costs more than disagreeing with
> a right one, because the next round will not catch it.