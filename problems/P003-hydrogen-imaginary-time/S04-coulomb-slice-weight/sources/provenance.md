# Provenance ledger — P003.S04

One row per tagged claim in `final/final.md`, which is `answers/answer-3.md` with §1, §10 and §11 moved out. Built from the tags in the text, listed by `assets/code/log/extract_tags.py` (output in `extract_tags.out`), not from the Sources section. Tags in this answer are plain brackets such as [D] and [A1]. Equation numbers and sections are those of answer-3. "Verified" records the status the answer gave: `tool` means the locator was retrieved in session, `no` means recall, and `n/a` covers derivations, assumptions and checks. "Load-bearing" says whether a final result in §5 would fall if the claim were wrong.

| Eq. / section | Tag | Claim | Source | Locator | Verified | Load-bearing |
|---|---|---|---|---|---|---|
| §2.3, after (0.1) | [A1] | $V = -q^2/\vert\mathbf y\vert$ with $q^2 > 0$; buys $-V \ge 0$ for Tonelli | assumption | — | n/a | no (R6: with $q^2<0$ every bound holds for $\vert I_V\vert$) |
| §2.3, after (0.1) | [A2] | $\tau, D > 0$; $u \in (0,\tau)$ open; end points of measure zero | assumption | — | n/a | yes (benign) |
| (A1)–(A2) | [D] | both squares expanded and collected in $\mathbf y$ | derived here | — | n/a | yes, for (a) |
| (A2)–(A3) | [D] | $1/u + 1/s = \tau/us$; the mean $\mathbf m(u)$ | derived here | — | n/a | yes, for (a) |
| (A3)–(A4) | [D] | $\mathbf y$-independent remainder equals $-\vert\mathbf x-\mathbf x'\vert^2/4D\tau$; $\sigma^2 = 2Du(\tau-u)/\tau$ | derived here | — | n/a | yes, for (a) |
| (A5)–(A7) | [D] | prefactors combine to $(2\pi\sigma^2)^{-3/2}$; $\Pi_u$ is the Gaussian with mean (A3) and covariance (A7) | derived here | — | n/a | yes, result (a) |
| (B1) | [D] | Tonelli: $-I_V = q^2\int_0^\tau du\,\mathbb E\vert\mathbf Y_u\vert^{-1} \in [0,\infty]$ | derived here | — | n/a | yes |
| (B1) | [A1] | invoked: non-negative integrand | assumption (as above) | — | n/a | as [A1] |
| (B2), Lemma 1 | [D] | $h(z) = \operatorname{erf}(z)/z$ as $\int_0^1$; bounds (i)–(iv) | derived here | — | n/a | yes |
| (B3), Lemma 2 | [D] | Gaussian average of $1/\vert\mathbf y\vert$ is $\operatorname{erf}(a/\sqrt2\sigma)/a$ (shell computation in spherical coordinates) | derived here | — | n/a | yes |
| (B4)–(B5) | [D] | substitution $u = \tau t$ | derived here | — | n/a | yes |
| (B6)–(B7) | [D] | substitution $t = \sin^2(\varphi/2)$; the one-dimensional form (B7) | derived here | — | n/a | yes, result (b) |
| (B8) | [D] | finiteness: integrand of (B7) bounded by $2/\sqrt\pi$ | derived here | — | n/a | yes |
| (B8)–(B9) | [A1] | invoked in the finiteness argument | assumption (as above) | — | n/a | as [A1] |
| (B10) | [D] | value at the origin $-q^2\sqrt{\pi\tau/D}$ | derived here | — | n/a | yes |
| (B11) | [D] | uniform bound, sharp, attained only at the origin | derived here | — | n/a | yes |
| §3.2.4, before (B12) | [D] | on the diagonal $a(t) = \vert\mathbf x\vert$ is constant; (B5) reduces to one integral | derived here | — | n/a | yes, for (B13) |
| (B12) | [D] | Craig's identity, proved here for $y \ge 0$ | derived here | — | n/a | yes, for the closed form (B13); not for (B14) (convergence check, item 2) |
| (B13) | [D] | diagonal closed form $\Phi(\rho)$ and bounds on $\Phi$, $\mathcal F$ | derived here | — | n/a | yes |
| (B13a)–(B13c) | [D] | comparison of $J(\mathbf x,\mathbf x')$ with $\tfrac12 J(\mathbf x,\mathbf x) + \tfrac12 J(\mathbf x',\mathbf x')$ and its remainder bound | derived here | — | n/a | yes, for (B14)–(B15) |
| (B14)–(B15) | [D] | small-distance expansion with coefficient $q^2/2D$ and explicit remainder bound | derived here | — | n/a | yes |
| §3.2.4, remark after (B15) | [D] | an s-wave eigenfunction regular at 0 has $\chi'(0)/\chi(0) = -q^2/2D$ (Kato cusp) | derived here | — | n/a | no (interpretation) |
| (B16) | [D] | split $\operatorname{erf} = 1 - \operatorname{erfc}$: $I_V = I_{\mathrm{cl}} + I_{\mathrm q}$ | derived here | — | n/a | yes |
| (B16) | [D] | $I_{\mathrm{cl}}$ in closed form via $g_\pm = \vert\mathbf y\vert \pm y_\parallel$, collinear case included (round 2) | derived here | — | n/a | yes |
| (B17) | [D] | erfc bound on the quantum correction, $O(e^{-d^2/D\tau})$ | derived here | — | n/a | yes |
| (B18)–(B19) | [D] | through-nucleus asymptotics $\mathbf x' = -\mathbf x$ | derived here | — | n/a | yes |
| (B19) | [S] | $\psi(\tfrac12) = -\gamma_{\mathrm E} - 2\ln 2$ | specialfunctionswiki | page "Digamma at 1/2", `https://specialfunctionswiki.org/index.php/Digamma_at_1/2` | tool | only the $O(1)$ constant in (B19) (R3); checked numerically by B6(ii) |
| (B20) | [D] | $\vert I_V\vert = O(\ln M/M)$, cases (i)–(iii) and $\boldsymbol\Delta = 0$ (case (iii) expanded in round 2) | derived here | — | n/a | yes |
| §3.3.1 | [D] | $w$ symmetric and positive; $T_\tau$ bounded and self-adjoint, $\Vert T_\tau\Vert \le e^{q^2\sqrt{\pi\tau/D}}$ (Schur) | derived here | — | n/a | yes |
| (C1) | [D] | rotation invariance; Legendre expansion of $W(r,r',\mu)$ | derived here | — | n/a | yes |
| (C1) | [S] | Legendre orthogonality $\int_{-1}^1P_lP_{l'}d\mu = 2\delta_{ll'}/(2l+1)$ | DLMF | eq. 14.17.6 with $m = 0$ | tool | yes (normalisation of (C2)) |
| (C2) | [D] | check of the coefficient $(2l+1)/4\pi$ | derived here | — | n/a | yes |
| (C2) | [S] | addition theorem and orthonormality of $Y_{lm}$ | DLMF | eqs. 14.30.9 and 14.30.8 | tool | yes |
| (C3) | [D] | $T_\tau(\chi Y_{lm}) = (\mathcal W_l\chi)Y_{lm}$ | derived here | — | n/a | yes |
| (C3) | [D] | justification of the two interchanges: Fubini and $L^2(S^2)$ convergence (round 2) | derived here | — | n/a | yes |
| (C3) | [R] | Weierstrass approximation theorem (completeness used in the $L^2$ argument) | recall | — | no | the justification of (C3) only (R15); C3 checks the reconstruction numerically |
| (C4) | [D] | normalisation; reduced radial function and $K_l = rr'w_l$ on $L^2(dr)$ | derived here | — | n/a | yes |
| (C5)–(C6) | [D] | the $v$-substitution; radial kernel (C6) | derived here | — | n/a | yes |
| (C7) | [D] | free check: $V = 0$, $l = 0$ gives the image form | derived here | — | n/a | no (consistency) |
| (C7) | [D] | far-field shortcut and its error bound ($\operatorname{erfc}6$) | derived here | — | n/a | yes, for the numbers in (c) (checked by C4) |
| §3.3.3 | [A3] | truncation to $[0,R]$ | assumption | — | n/a | yes (R4; measured by box variants) |
| §3.3.3, (C8) | [D] | Nyström method on composite Gauss–Legendre panels | derived here | — | n/a | yes |
| (C9) | [A4] | states identified by radial node count | assumption | — | n/a | yes (R5; asserted in every run) |
| (C10) | [R] | Feynman–Kac representation of the exact kernel for this potential | recall | — | no | no (R1; only the check (C10)) |
| (C10) | [D] | Jensen: $w \le \rho$, hence $E_{1s}(\tau) \ge -\tfrac12$ | derived here | — | n/a | no (check) |
| (C11) | [D] | Rayleigh bound with the exact $\mathsf u_{10}, \mathsf u_{21}, \mathsf u_{32}$ | derived here | — | n/a | no (check) |
| (C12) | [D] | oscillator kernel in closed form from (A6) | derived here | — | n/a | control only |
| (C13) | [D] | spectrum of $\mathcal G$: $\lambda_{\mathrm G}\Theta^n$ on $\phi_n$ | derived here | — | n/a | control only |
| (C13) | [S] | Hermite generating function $e^{2\xi\zeta - \zeta^2} = \sum_n \zeta^n H_n(\xi)/n!$ | DLMF | eq. 18.12.15, read through the MaRDI mirror (Formula:6354) | tool | control only |
| (C13) | [R] | coefficient-sign majorant for applying $\mathcal G$ term by term | recall | — | no | control only (R14) |
| (C13)–(C14) | [R] | completeness of the Hermite functions $\phi_n$ in $L^2(\mathbb R)$ | recall | — | no | control only (R14; extra eigenvalues would make the control fail, not pass) |
| (C14) | [R] | shell structure $l = N, N-2, \dots$ of the isotropic oscillator | recall | — | no | control only (R2; tested by the control) |
| §3.4, Tables 1–4 | [N] | $E_{nl}(\tau)$, $\Delta E$, splittings, extension to $\tau = 1/256$ | computation | `assets/code/round-3/run_spectrum.py`, `run_spectrum_small.py`, `make_tables.py` | n/a (executed) | yes, results of (c) |
| §3.4, Table 5 | [N] | grid and box convergence of every eigenvalue | computation | `assets/code/round-3/analyze.py`, `make_tables.py` | n/a (executed) | yes (uncertainty $\Upsilon$, (C9)) |
| §3.4, Table 6 and items 1–4 | [N] | local exponents, Aitken limits of $p_k$, coefficients against $(D\tau^2/12)\langle\vert\nabla V\vert^2\rangle$ | computation | `assets/code/round-3/analyze.py`, `analyze_small.py`, `analyze_extrap.py` | n/a (executed) | yes, the measured order |
| §3.4, Table 7 | [N] | Aitken extrapolation of $E(\tau)$ to $\tau \to 0$ | computation | `assets/code/round-3/analyze_extrap.py`, `make_tables.py` | n/a (executed) | yes, the extrapolated levels |
| §4.2 | [N] | A1 symbolic completion of the square, A2 quadrature, A3 sampled paths | computation | `assets/code/round-3/check_a.py` | n/a (executed) | no (evidence) |
| §4.2, A1 | [A] | no sympy assumptions; `cancel` unconditional away from $u, s, D = 0$, excluded by [A2]; prefactor compared as squares | assumption inside the check | — | n/a | no (check only) |
| §4.2, A2 | [A] | $y$-range truncated at $\pm40\sqrt{D\tau}$ beyond the end points | assumption inside the check | — | n/a | no (check only) |
| §4.3 | [N] | B1–B7 on `slice_kernel.py`; B6(iii) fails 1 of 4 (reference side inaccurate, R18) | computation | `assets/code/round-3/check_b.py`, `diag_b6iii.py` | n/a (executed) | no (evidence) |
| §4.3, B1 | [A] | radial range truncated at $\vert\mathbf m\vert + 12\sigma$ | assumption inside the check | — | n/a | no (check only) |
| §4.4 | [N] | C1–C4 on the radial kernel | computation | `assets/code/round-3/check_c_kernel.py` | n/a (executed) | no (evidence) |
| §4.4, C1 | [R] | $\int_{-1}^1e^{z\mu}P_l(\mu)d\mu = 2i_l(z)$ (reference value only) | recall | — | no | no (R13) |
| §4.5 | [N] | exact hydrogen radial functions, normalisation, cusp ratio, $\langle r^{-4}\rangle$ | computation | `assets/code/round-3/hydrogen_exact.py` | n/a (executed) | no (evidence; $\langle r^{-4}\rangle$ enters the coefficient comparison) |
| §4.5 | [A] | `positive=True` for $r$ | assumption inside the check | — | n/a | no (check only) |
| §4.6 | [N] | control with the harmonic potential against (C14) | computation | `assets/code/round-3/check_c_controls.py` | n/a (executed) | no (evidence) |
| §4.7 | [N] | reproducibility of the production eigenvalues against round 1 | computation | `assets/code/round-3/compare_runs.py` | n/a (executed) | no (reproducibility) |
| §4.8 | [N] | analysis scripts on the round-3 data | computation | `assets/code/round-3/analyze*.py`, `make_tables.py` | n/a (executed) | as Tables 5–7 |
| §4.10 | [N] | round-3 code and logs identical to round 2 (two runs; run 1 failed on a wall-clock column) | computation | `assets/code/round-3/compare_r3.py` | n/a (executed) | no (reproducibility) |
| §4.10 | [N] | presentation lint, with a positive control on answer-2 | computation | `assets/code/round-3/lint_doc.py` | n/a (executed) | no (presentation) |
| §6 | [?] | second-cumulant heuristic $\Delta E \simeq (D\tau^2/12)\langle\vert\nabla V\vert^2\rangle$ | low confidence | — | n/a | no (R11; interpretation only) |

Notes.

1. The Risk register (§7) and the Sources section (§8) repeat tags of the claims above in their own columns ([R], [S], [A1], [A3], [A4], [?]). Those are cross-listings, not separate claims, and have no rows here. The six tags in §10 of answer-3 belong to the Response to audit 1, which is filed in `audits/response-to-audit-1.md`.
2. §2.1 uses the DLMF definitions of erf and erfc (eqs. 7.2.1–7.2.2), and §3.3.2 cites DLMF §14.30 for $Y_{lm}$, without a tag. Both locators are in Sources, Used, with `{ver: tool}`.
3. No claim carries [V].
4. "Executed" means the scripts were run by the solver in rounds 1, 2 and 3. Audit 1 executed independent code of its own (a separate hydrogen solver, pass 6b). Audit 2 states that it did not re-execute the production runs or `check_b.py`.
