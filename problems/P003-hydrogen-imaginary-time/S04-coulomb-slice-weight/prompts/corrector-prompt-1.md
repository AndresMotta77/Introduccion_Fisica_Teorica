### Part B — Corrector prompt

Round 1 audit verdict: `ACCEPT-WITH-FIXES`. Produce a full rewritten answer (`answer-2.md`), not a patch.

#### Findings from Audit 1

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

#### Frozen sections

* §3.1 (Part (a)), eqs. `(A1)`–`(A7)`
* §3.2.1–§3.2.4 (Part (b) through small-distance asymptotics), Lemma 1, Lemma 2, eqs. `(B1)`–`(B15)`
* §3.2.5 eqs. `(B17)`–`(B19)`
* §3.3.1–§3.3.2 eqs. `(C1)`, `(C2)`, `(C4)`–`(C7)`
* §3.4 Tables 1–7 numerical values
* §4.2 (`check_a.py`), §4.5 (`hydrogen_exact.py`), §4.6 (`check_c_controls.py`)

Do not rewrite these. If you believe one is wrong, raise it as a rebuttal rather than editing it.

#### Disagreement clause

> If you believe a finding is mistaken, do not comply with it. Under that finding's id, write a rebuttal with an argument or a computation. A point you concede and a point you contest must be visibly different in your reply. Agreeing with a wrong finding costs more than disagreeing with a right one, because the next round will not catch it.

#### Required output

> Return the full answer again in the same section structure, plus a section `Response to audit 1` containing one row per finding id: accepted / rejected / partial, what changed, and where. Update the Risk register and the Sources section to reflect the changes. Re-run the verification code and paste the new output; do not carry the old output forward.

The protocol in prompt0 §6 and the output format in §7 still apply in full.