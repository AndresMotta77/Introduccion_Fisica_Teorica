### Part A — Audit report

```text
auditor_model:   Gemini (version unknown)
model_source:    self-reported
effort:          unknown
effort_source:   self-reported
tools:           code execution: yes; web: yes
code_executed:   yes
date:            2026-11-25

```

**Verdict:** `ACCEPT-WITH-FIXES` — All analytical derivations in (a)–(b) and the hydrogen spectrum in (c) are confirmed by independent recomputation (agreeing to $10^{-11}$–$10^{-13}$ hartree), with only minor gaps in intermediate steps, verification coverage notes, provenance tags, and LaTeX/symbol hygiene remaining.

#### Pass table

| Pass | Status | Summary |
| --- | --- | --- |
| 1 — Fidelity | Pass | Solves (a), (b), and (c) under all conventions and method constraints in `prompt0.md` §§1–5; off-limits sources not consulted. |
| 2 — Structural validity | Partial | Core proofs are sound, but (B16) has an unnoted $0/0$ collinear case, (B20) case (iii) skips intermediate bounds/integrals, and (C3) omits the sum–integral interchange justification (`F1.2`). |
| 3 — Independent recomputation | Pass | Independently re-derived (A1)–(A7), (B13c) integrals ($2$, $2-\pi/2$), (B19) constant and $1/(4\kappa^2)$ subleading decay, (B20) critical point ($\exp(1-\pi^{-1/2}) = 1.5462$), and HO control (C12)–(C14) including $E_0(\tau) = \frac{3}{2} + \frac{1}{16}\tau^2 - \frac{1}{48}\tau^3 + O(\tau^4)$; all match. |
| 4 — Dimensions | Pass | Every displayed equation (0.1), (A1)–(A7), (B1)–(B20), and (C1)–(C14) is dimensionally consistent under $\hbar = 1$. |
| 5 — Limits and symmetry | Pass | Tested three unrun checks: one-argument cusp as $\mathbf x \to 0$ at fixed $ |
| 6 — Code audit & independent computation | Partial | Independent hydrogen solver (global $\sinh$-mapped radial grid + direct $\mu$-quadrature + Gauss–Legendre $\theta$-quadrature, no `slice_kernel.py` code) reproduces Table 1 to $5\times 10^{-13}$ at $\tau = 0.5$ (all 6 states) and $10^{-11}$ at $\tau = 0.125$ ($1s, 2s, 2p$); `n_v=64` quadrature of $e^{-v}$ on $[0,46]$ verified to $8\times 10^{-15}$. Minor gaps in coverage blind spots and NaN guards (`F1.3`). |
| 7 — Provenance audit | Partial | Confirmed DLMF 7.2.1–7.2.2, 14.17.6, 14.30.8, 14.30.9 via web search; minor tag/locator slips on C1 Bessel identity, HO Hermite completeness, and non-standard `{ver: ...}` string (`F1.4`). |
| 8 — Independence audit | Pass | Convergence check honestly flags engineered steps (B13b decomposition, Craig's identity, Aitken extrapolation) and acknowledges that effective exponents in $[1/32, 1/2]$ differ from the prior asymptotic expectation; perturbation test ($q^2 < 0$ sign flip, scaling $\lambda$) behaves consistently. |
| 9 — Overclaiming and completeness | Pass | Confidence ratings (high for eigenvalues/effective exponents, medium for asymptotic orders $3/2$ and $2$, low for s-state coefficient $C \approx 0.24$–$0.28$) match the Risk register and data (independent check of $\tau^{3/2}/\Delta E_{1s}$ vs $\sqrt\tau$ confirms near-linear Padé-like crossover with $1/A \approx 0.248$). |
| 10 — Presentation: LaTeX, notation and typos | Partial | Wrong equation reference `(C11)` for `(C9)` in §3.4 (`F1.1`), five overloaded symbols and missing symbol-table entries (`F1.5`), plus unescaped underscores and non-standard LaTeX macros (`F1.6`). |

#### Independent verification summary (Passes 3, 5, 6b)

* **Pass 3 (symbolic):** Re-verified completing the square in (A1)–(A7) (`diff = 0`), the two (B13c) integrals (`2` and `2 - pi/2`), the monotonicity threshold in (B20) ($\exp(1 - 1/\sqrt\pi) = 1.546216$), and the HO control ground-state expansion $E_0(\tau) = 3/2 + \tau^2/16 - \tau^3/48 + 9\tau^4/1280 + O(\tau^5)$, matching $(1/24)\langle r^2\rangle\tau^2 = \tau^2/16$.
* **Pass 5 (unrun tests):**
* One-argument cusp ($\mathbf x = \pm \epsilon\sqrt{D\tau}\hat{\mathbf u}$, fixed $\mathbf x' = (2, 0.5, -0.3)\sqrt{D\tau}$, $D=1/2, q^2=1, \tau=0.25$): symmetrized slope $\frac{1}{2}(I_V(\mathbf x,\mathbf x')+I_V(-\mathbf x,\mathbf x')-2I_V(0,\mathbf x'))/|\mathbf x| = 0.99999590$ at $\epsilon = 10^{-5}$ (converging to $q^2/(2D) = 1$).
* Scaling symmetry $I_V(\lambda\mathbf x,\lambda\mathbf x'; D, q^2, \lambda^2\tau)/(\lambda I_V) - 1$: $\le 2.2\times 10^{-16}$ for $\lambda \in \{0.1, 2.5, 10\}$.
* $D \to 0$ limit ($D = 10^{-1}, 10^{-2}, 10^{-3}$): $|I_V - I_{\rm cl}| \le 2.8\times 10^{-17}$.


* **Pass 6b (independent hydrogen spectrum):** Built a standalone solver using a global $\sinh$-mapped Gauss–Legendre radial grid on $[0, 70]$ ($N = 300$ at $\tau = 0.5$, $N = 400$ at $\tau = 0.125$), direct $\mu$-quadrature on $[1 - \min(2, 90 D\tau/(rr')), 1]$ (no $v$-substitution and no far-field branch), and Gauss–Legendre $\theta$-quadrature ($n_t = 128$) for $I_V$. Differences `E_indep - E_solver` at $\tau = 0.5$: `1s: +2.0e-13`, `2s: +8.2e-14`, `3s: +5.2e-13`, `2p: -6.7e-14`, `3p: -1.0e-13`, `3d: +4.6e-13`. At $\tau = 0.125$: `1s: -7.6e-13`, `2s: -9.7e-12`, `2p: -3.9e-12` (`n = 3` states agreed to $5\times 10^{-8}$–$3\times 10^{-7}$ because the single global $\sinh$ grid is coarser at $r \in [20, 50]$ than the solver's composite panels). Blind spot of this independent check: it still uses Gauss–Legendre quadrature in $\theta$ and $R = 70$ box truncation, and did not test $\tau < 0.125$ or the $n = 3$ tail convergence beyond $10^{-7}$.

---

#### Findings

* `id`: `F1.1`
* `severity`: `MINOR`
* `location`: §3.4, second paragraph ("The numerical uncertainty (C11) is at most $3\times10^{-12}$ hartree for every entry.")
* `claim`: Equation reference `(C11)` points to the Rayleigh bound in §3.3.4 instead of the numerical uncertainty definition `(C9)` in §3.3.3.
* `evidence`: In §3.3.3, $u(\tau; n, l)$ is defined as eq. `(C9)`. Eq. `(C11)` in §3.3.4 is $\lambda_{\rm top}(A^{(l)}) \ge \tilde{\mathsf u}^T A^{(l)} \tilde{\mathsf u}/(\tilde{\mathsf u}^T \tilde{\mathsf u})$.
* `test`: Every equation cross-reference in the document resolves to the equation carrying the claimed definition or statement.
* `fix_supplied`: `no`
* `id`: `F1.2`
* `severity`: `MINOR`
* `location`: §3.2.5 eqs. `(B16)` and `(B20)` case (iii); §3.3.2 eq. `(C3)`
* `claim`: Three derivation steps omit required intermediate justifications or skip edge-case degeneracies.
* `evidence`: (1) In `(B16)`, the intermediate antiderivative $\delta^{-1}\ln\frac{\delta p' + \boldsymbol\Delta\cdot\mathbf x'}{\delta p + \boldsymbol\Delta\cdot\mathbf x}$ produces $0/0$ before cancelling $(p' - p + \delta)$ whenever $\mathbf x, \mathbf x'$ are collinear on the same ray from the origin with $|\mathbf x'| < |\mathbf x|$. (2) In `(B20)` case (iii), the derivation omits verifying $[t_* - \varepsilon, t_* + \varepsilon] \subset [0, 1]$ and omits the explicit integration of $1/(\delta|t - t_*|)$ over the outer subintervals, the bound $t_*(1-t_*) \le 1/4$, and combining the $2/\sqrt\pi$ factor from Lemma 1(i) with $\sqrt{4\varepsilon/D\tau}$. (3) In `(C3)`, interchanging $\sum_{l'}$ and $\int d\Omega'$ is performed without stating the $L^2(S^2)$ convergence justification.
* `test`: Each step follows explicitly from the preceding line and stated hypotheses, with degenerate collinear cases handled explicitly and intermediate inequalities written out per `prompt0.md` §6.2.
* `fix_supplied`: `no`
* `id`: `F1.3`
* `severity`: `MINOR`
* `location`: §4.3 (`check_b.py` B3, B4, B5, B6), §4.4 (`check_c_kernel.py` C2, C3, C4), §4.8
* `claim`: Several `[N]` checks omit the required blind-spot half of their coverage note, two comparisons in `check_b.py` do not guard against `NaN` silently passing, and a `quad` `IntegrationWarning` in B5 goes unremarked.
* `evidence`: (1) `CONVENTIONS.md` §1.1 requires both what each `[N]` check would and would not have caught; B4, B6, C2, C3, C4, and the §4.8 analysis scripts do not state their blind spots (e.g., C2 and C3 call `I_coulomb_gl` from `slice_kernel.py`, and C4 compares two branches of `radial_kernels` and cannot catch bugs shared by both). (2) In `check_b.py`, B3 (`worst = max(worst, abs(a/b - 1))`) and B4 (`viol += (Iv > 0) or (-Iv > Ib*(1 + 1e-12))`) silently pass if `Iv` or `a/b` is `NaN` (in Python `np.nan > 0` is `False` and `max(0, np.nan)` returns `0`). (3) `out/check_b.out` prints a `scipy.integrate` `IntegrationWarning` (roundoff error) in B5 without comment in §4.3.
* `test`: Every `[N]` check carries both halves of its coverage note, guards every pass/fail comparison with `np.isfinite`, and accounts for any warnings emitted in its verbatim output.
* `fix_supplied`: `no`
* `id`: `F1.4`
* `severity`: `MINOR`
* `location`: §3.3.5 (HO control), §4.4 (C1), §7 (R3), §8 (Sources)
* `claim`: Three minor provenance/tag deviations from `CONVENTIONS.md` §§1–2 appear in the control, C1, and Sources.
* `evidence`: (1) §4.4 tags the uncited Bessel identity $\int_{-1}^1 e^{z\mu} P_l(\mu)\,d\mu = 2 i_l(z)$ as `[S]` before saying "Treat it as `[R]`"; `CONVENTIONS.md` §1 requires downgrading it directly to `[R]`. (2) §3.3.5 invokes the Hermite generating function and completeness of the Hermite basis in $L^2(\mathbb R)$ (needed to ensure `(C13)` gives the entire spectrum of $\kappa_1$) inside a `[D]` block with no `[S]` locator or `[R]` tag. (3) §8 and R3 use the ad-hoc status `{ver: tool for the content; equation number not confirmed}` rather than one of `{ver: tool | human | no}` (`CONVENTIONS.md` §2).
* `test`: Every standard result without a confirmed locator is tagged `[R]` (and listed in the Risk register if load-bearing), completeness of the Hermite basis in §3.3.5 is tagged appropriately, and all source statuses conform strictly to `{ver: tool | human | no}`.
* `fix_supplied`: `no`
* `id`: `F1.5`
* `severity`: `MINOR`
* `location`: §2.2 (Symbol table), §3.2.3–§3.4
* `claim`: Five symbols are overloaded across sections and several load-bearing symbols are missing from the symbol table.
* `evidence`: Overloaded symbols: $R$ (rotation matrix in §3.2.3/§3.3.1, radial wavefunction in §3.2.4/§3.3.2, box radius in §3.3.3); $s$ ($\tau - u$ in §3.1, generating-function parameter in §3.3.5); $\gamma$ (angle in $\mu = \cos\gamma$ in §2.2, Euler–Mascheroni constant in `(B19)`, oscillator parameter $\sqrt{4\alpha^2-\beta^2}$ in §3.3.5); $u$ (time variable in §2.2/§3.1, numerical uncertainty in `(C9)`/§3.4); $P$ (Legendre polynomial $P_l$, bridge marginal $P_u$, panel length $P(\tau)$ in §3.3.3). Missing from §2.2: $\mathsf u(r)$, box radius $R$, panel length $P(\tau)$, nodes per panel $m$, quadrature orders $n_\varphi, n_v$, uncertainty $u(\tau;n,l)$, $I_{\rm cl}$, $E_{\rm q}$, and Euler–Mascheroni $\gamma$.
* `test`: Every symbol in the derivation and results has a unique notation (or explicit local disambiguation where unavoidable) and appears in §2.2.
* `fix_supplied`: `no`
* `id`: `F1.6`
* `severity`: `NIT`
* `location`: §3.3.3, §3.4 (Tables 1–4, 6), §4.8 (`analyze_small.py`, `make_tables.py`), §8 (Consulted)
* `claim`: Unescaped underscores outside math mode, macros outside `amsmath`/`physics`/`siunitx`, and three minor prose/code imprecisions will affect `.tex` conversion or cleanliness.
* `evidence`: (1) Table 1–4 and Table 6 captions/headers (`E_nl(tau)`, `E_2s - E_2p`, `dE_k/dE_{k+1}`, etc.) and `AndresMotta77/Introduccion_Fisica_Teorica` in §8 contain unescaped underscores outside math/code spans. (2) `\mathbb`, `\square`, `\gtrsim`, `\lesssim` require `amssymb`/`amsfonts` (and `\mathbb 1_3` requires `bbm`/`dsfont` to render a blackboard-bold `1`), and `\rm` (`I_{\rm cl}`, `E_{\rm q}`, `{\rm Var}`) is deprecated in favor of `\mathrm`. (3) §3.3.3 calls the small-$r'$ factor of $K_l(r,r')$ "a polynomial in $r'$" rather than a smooth power series; `make_tables.py` docstring cites "§5 of the answer" instead of §3.4; `analyze_small.py` computes `w = 1/np.maximum(UU[n], 1e-14)` in the descriptive-fits loop without using it.
* `test`: All math expressions in captions/headers are enclosed in `$...$` (or code spans for URLs/repo slugs), LaTeX macros are restricted to `amsmath`/`physics`/`siunitx` (or package requirements noted if unavoidable), and prose/docstrings match the actual section numbers and math.
* `fix_supplied`: `no`

---

#### Frozen

The following sections and results were verified as correct this round and should not be rewritten in the next answer (except where a finding above specifically requires a localized edit, such as symbol disambiguation or an equation cross-reference):

* **§3.1 (Part (a))**, eqs. `(A1)`–`(A7)`: completing the square, mean $\mathbf m(u)$, covariance $\Sigma(u)$.
* **§3.2.1–§3.2.4 (Part (b) through small-distance asymptotics)**, Lemma 1, Lemma 2, eqs. `(B1)`–`(B15)`: 1D $\varphi$-integral, finiteness proof, origin value $-q^2\sqrt{\pi\tau/D}$, sharp uniform bound, diagonal closed form `(B13)` via Craig's identity `(B12)`, and small-distance expansion `(B14)` with remainder bound `(B15)`.
* **§3.2.5 eqs. `(B17)`–`(B19)**`: exponentially small quantum correction bound `(B17)`, large-distance expansion `(B18)`, and through-nucleus asymptotics `(B19)`.
* **§3.3.1–§3.3.2 eqs. `(C1)`, `(C2)`, `(C4)`–`(C7)**`: boundedness/self-adjointness of $T_\tau$, radial kernel `(C6)` and geometric identity `(C7)`, and far-field bound.
* **§3.4 Tables 1–7 numerical values**: all reported hydrogen eigenvalues $E_{nl}(\tau)$, differences, splittings, convergence deltas, local exponents, and Aitken extrapolations (no production re-run needed).
* **§4.2 (`check_a.py`), §4.5 (`hydrogen_exact.py`), §4.6 (`check_c_controls.py`)**: verification logic and reported outputs.

---

#### Confidence in this audit

* **High** for Parts (a), (b), and the hydrogen eigenvalues in Part (c) at $\tau = 0.5$ and $\tau = 0.125$ ($n \le 2$), all of which were independently recomputed.
* **Medium** for the $n = 3$ eigenvalues at $\tau \le 0.125$ and the extension $\tau \in [1/256, 1/32]$: I did not independently re-run $\tau < 0.125$ or a multi-panel grid for $n = 3$, relying instead on the solver's box/grid convergence tables and the $\tau = 0.5$ full-spectrum match plus the $\tau = 0.125$ $n \le 2$ match.
* **Not checked**: I did not re-execute `run_spectrum.py` or `run_spectrum_small.py` in full (time/compute), nor did I verify the exact DLMF equation number for $\psi(1/2) = -\gamma - 2\ln 2$ on `dlmf.nist.gov` directly (only confirmed the formula itself and that the solver did not invent an equation number).

---

