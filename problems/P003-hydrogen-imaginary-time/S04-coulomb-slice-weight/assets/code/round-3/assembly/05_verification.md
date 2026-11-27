## 4. Verification

All code below was re-run in round 3 (2026-11-26), into an output directory emptied first. No round-1 or round-2 output is carried forward. No script used in rounds 1–2 was edited in round 3. `compare_r3.py` (§4.10) checks that every script is byte-identical to round 2 and that every log equals its round-2 counterpart apart from wall-clock timings. The round-1 runs, including the failed and revised ones, are documented in `answer-1.md` §4 and in the round-1 archive; the round-2 runs in `answer-2.md` §4.9. §4.9 lists every round-3 run and its outcome. Descriptions below of what changed in round 2 are kept, since they remain true of the code.

### 4.1 Self-check battery

1. Dimensions. With $\hbar = 1$:
   - $\sigma^2 = 2Du(\tau-u)/\tau$ has units $[EL^2][E^{-1}] = L^2$, so (A6) is a density in $L^{-3}$.
   - $q^2\sqrt{\tau/D}$ has units $[EL]\,[E^{-1}]^{1/2}/[EL^2]^{1/2} = 1$, so (B7)–(B11) are dimensionless, as $I_V$ must be.
   - $(q^2/2D)|\mathbf x|$ has units $[EL]/[EL^2]\cdot L = 1$, consistent in (B14). In (B15), $\rho_x, \rho_\Delta$ are dimensionless.
   - $q^2\tau/|\mathbf x|$ in (B13), (B16), (B19) is dimensionless.
   - $K_l$ in (C6) carries $(4\pi D\tau)^{-1/2}$, an inverse length, as a kernel on $L^2(dr)$ must. The HO quantities in (C12)–(C14): $\alpha, \beta$ are inverse squared lengths and $\mathcal N\lambda_{\mathrm G}^3$ is dimensionless.
   - $E_{nl}(\tau) = -\ln\lambda/\tau$ is an energy.
   All consistent.
2. Limiting cases.
   - $\tau \to 0$: $|I_V| \le q^2\sqrt{\pi\tau/D} \to 0$ and $w \to \rho_0 \to \delta$. The data give $E_{nl}(\tau) \to E_n$ (Table 7).
   - $D \to \infty$: $I_V \to 0$, the free limit.
   - $D \to 0$ at fixed $\mathbf x, \mathbf x'$ off the nucleus: $z \to \infty$ in (B7) and $I_V \to I_{\mathrm{cl}}$, the classical straight-line action (B16).
   - $q \to 0$: $I_V \to 0$.
   - $|\mathbf x|, |\mathbf x'| \to \infty$: $I_V \to 0$ (B18), (B20).
   - $\tau\to\infty$ is outside the purpose of a short-time kernel. (B11) still holds, so nothing diverges.
3. Reduction to known simpler cases.
   - $V = 0$: (C6) reduces to the half-line image kernel (C1 check) and, for $l = 1, 2$, to the modified-spherical-Bessel form.
   - Harmonic potential: the full pipeline reproduces the exact spectrum of $T_\tau$ to $10^{-14}$ (control).
   - For $l\ge1$ the energy error approaches the smooth-potential estimate $(Dq^4\tau^2/12)\langle r^{-4}\rangle$ ($3d$: ratio $1.0006$).
   - The diagonal closed form (B13) tends to $\tau V(\mathbf x)$ at large $|\mathbf x|$.
4. Symmetries.
   - $I_V(\mathbf x,\mathbf x') = I_V(\mathbf x',\mathbf x)$ and $O(3)$ invariance are proven in §3.2.3 and used in (C1). Each $\lambda$ of $\mathcal K_l$ is $(2l+1)$-fold degenerate by (C5).
   - The accidental $SO(4)$ degeneracy of hydrogen is broken, as it should be for an approximate kernel: the splittings are nonzero and vanish as $\tau \to 0$ (Table 3).
5. Signs. $V < 0$ gives $I_V < 0$ and $w > \rho_0$: the kernel is enhanced near the nucleus. The energy errors are positive, consistent with (C10) for 1s. The cusp coefficient in (B14) has the sign that makes $e^{-I_V}$ decrease away from the nucleus, as $|\psi_{ns}|$ does.
6. Order of magnitude, realistic parameters. At $\tau = 1/16$ hartree$^{-1}$ (a typical path-integral slice for hydrogen):
   - $I_V(0,0) = -\sqrt{2\pi/16} = -0.627$, so the kernel at the nucleus is enhanced by $e^{0.627} = 1.87$;
   - the 1s energy error is $2.0\times10^{-3}$ hartree (55 meV);
   - the 2s–2p splitting is $2.4\times10^{-4}$ hartree.
   These are plausible magnitudes for a first-order short-time approximation.
7. Boundary conditions. The radial eigenvectors behave as $r^{l+1}$ at the origin because the kernel does ($K_l \propto r'^{\,l+1}$). They decay at the box edge: box convergence in Table 5. The radial node counts are $n - l - 1$ in every run (asserted).
8. Degenerate and special cases.
   - $u \to 0, \tau$ ($\sigma \to 0$): handled in (B9) as integrable singularities and by the $\varphi$-substitution.
   - $a = 0$ in $\operatorname{erf}(a/b)/a$: replaced by $h(0)$ (Lemma 1); the code uses a series for $z < 10^{-4}$.
   - Segment through the nucleus: (B19).
   - $\mathbf x = 0$ or $\mathbf x' = 0$: end points of (B7).
   - $rr' \to 0$ in $\mu(v)$: never at Gauss nodes; $v_{\max}\to0$ is handled by the rule on $[0, v_{\max}]$.
   - $|\boldsymbol\Delta| \to 0$ in (B16): log1p form in the production code; the collinear configurations, including the one where round 1's intermediate form was $0/0$, are covered by the round-2 derivation (B16) and checked in B6(iii).
   - Exchanges of limit and integral: Tonelli (non-negative integrands) in (B1); dominated convergence with explicit majorants for continuity, for $F'(c)$, and in (B19); Fubini and $L^2(S^2)$ convergence in (C3) (round 2).
   - Division by $d^2$ in (B17): only for $d > 0$.
   - $2\alpha > \beta > 0$ in the HO control: holds for $\tau < \sqrt6$.

### 4.2 Checks of part (a)

`check_a.py`. [N]

- A1 (symbolic). Tests the completing-the-square identity (A4) and the prefactor identity (A5) for one Cartesian component. The 3D statement is the product over components.
  It would have caught a wrong $\mathbf m$, $\sigma^2$, constant term or prefactor.
  It would not catch a misreading of the problem's kernel (both sides use my transcription of $\rho_0$). It is the same algebra done by sympy, so it is an algebra check, not a physics check.
  [A] No sympy assumptions are declared. `cancel` acts on rational functions and is unconditional away from $u, s, D = 0$, which [A2] excludes. The prefactor is compared as squares to avoid choosing a branch; both sides are positive under [A2].
  A deliberately wrong $\sigma^2$ is shown to fail.
- A2 (quadrature). Starts from the raw product of free kernels: one Cartesian factor, adaptive quadrature. Tests normalisation, mean and variance at 8 random parameter sets and at $u/\tau = 10^{-6}, 10^{-3}, 1 - 10^{-3}, 1 - 10^{-6}$. Tolerance $10^{-8}$ relative.
  It would have caught errors in (A6)–(A7) and in the Chapman–Kolmogorov normalisation.
  It would not catch off-diagonal covariance, since one factor at a time is integrated; A3 covers that.
  [A] Truncation of the $y$-range at $\pm40\sqrt{D\tau}$ beyond the end points (neglected weight below $e^{-400}$).
  Run 1 failed 2 of 12 cases, the two closest to the end points: adaptive quadrature saw only half of a peak of width $5\times10^{-4}$ that sat on a break point. I changed the check, not the derivation: break points at multiples of the widths $\sqrt{2Du}$, $\sqrt{2D(\tau-u)}$ of the individual free kernels, which are properties of the problem data, not of the claimed result. Run 2 passes all 12 at $\le 8\times10^{-14}$. The run-1 code diff and run-1 output are in `answer-1.md` §4.2 (not repeated here, since round-1 output is no longer carried forward).
- A3 (sampled paths). Free Brownian paths with Gaussian increments of variance $2D\,dt$ per component (the definition of $\rho_0$), started at $\mathbf x$ and weighted by $\rho_0(\mathbf W(u),\mathbf x';\tau-u)$. The weight is the exact conditional endpoint density by the Markov property, so this does not use the completed square. Tests the 3D mean and the full $3\times3$ covariance at five times. Seed 20261113, $4\times10^5$ paths.
  It would have caught errors of order $1\%$: a factor-2 error in $\sigma^2$ gives $z = 277$.
  It would not catch errors below the statistical resolution: the standard errors are $0.2$–$1\%$ (effective sample size $2\times10^4$–$3\times10^5$).

{{FILE:code/check_a.py}}

Output (round-3 re-run; identical to round 1's run 2 and to round 2). Note on audit finding F1.3(2), which did not list this script: A3 combines three z-scores with Python's built-in `max`, which would hide a NaN in the second or third position. Each printed entry is itself a numpy maximum over components, which does propagate NaN, and all fifteen printed values are finite. So this run is unaffected. The script is frozen and was not edited (R16).

{{FILE:out/check_a.out}}

### 4.3 Checks of part (b)

The code under test is `slice_kernel.py`: (B7) by adaptive and by Gauss–Legendre quadrature, (B13), (B16), and the radial kernel (C6) used in (c). Its executable code is unchanged from round 1; only the `radial_kernels` docstring was corrected (`ast_compare.py`, below). The checks are in `check_b.py` [N], revised in round 2 for audit findings F1.2 and F1.3. The diff against round 1 is given after the output.

Pass/fail hygiene (round 2). Every pass/fail comparison is guarded with `np.isfinite`, and NaN counts as failure. Every warning raised anywhere in the script is counted per section; round 1 relied on Python's default filter, which prints only the first warning per source line. Every call of the code under test that raised a warning is re-evaluated by an independent mpmath tanh-sinh quadrature of (B7) at 30 and 40 digits. In B5 and B7, the verdict is re-taken with the mpmath value.

- B1. Tests Lemma 2 (equation (B3)) against a tensor Gauss–Legendre quadrature in spherical coordinates centred on the nucleus, and against Monte Carlo, at $|\mathbf m|/\sigma \in \{0, 0.01, 0.3, 1, 2.5, 5\}$ in random directions.
  Would have caught: a wrong prefactor or argument scaling in (B3), e.g. $|\mathbf m|/\sigma$ for $|\mathbf m|/\sqrt2\sigma$.
  Would not catch: a misuse of the lemma downstream (B2 covers that), or an error in my transcription of the Gaussian density, which both sides use.
  [A] Radial range truncated at $|\mathbf m| + 12\sigma$.
- B2 (the main check of (b)). Starts from the definition (0.1) with raw free kernels and $1/|\mathbf y| = (2/\sqrt\pi)\int_0^\infty e^{-k^2|\mathbf y|^2}dk$, then adaptive quadrature in $k$ and $u$. Eight points from the nucleus out to $\sim7\sqrt{D\tau}$.
  Would have caught: any error in (A6)–(A7), in Lemma 2, in the substitutions (B5)–(B7), or in the prefactor $\tfrac12q^2\sqrt{\tau/D}$. The negative control (variance doubled) is off by $11.5\%$.
  Would not catch: an error in the Gaussian representation of $1/r$ (an elementary identity), or an error shared by both sides. They share only the constant $\sqrt\pi$; `I_direct` uses none of the module's functions.
- B3. The diagonal closed form (B13), and with it Craig's identity (B12), against (B7) at $|\mathbf x|/\sqrt{D\tau} = 10^{-4}$–$20$.
  Would have caught: an error in (B12)–(B13).
  Would not catch: an error in (B7) itself (B2 covers it), or an error common to scipy's `erf` and `erfc`, which the two sides use separately.
- B4. Value at the origin (B10) at three parameter sets with a $10^{-13}$ criterion (new in round 2), and the bound (B11) on 400 random points.
  Would have caught: a sign error, a wrong origin value, or a bound violation by the implementation of (B7).
  Would not catch: an error in (B7) itself, since the bound is derived from (B7) and a wrong (B7) could still satisfy it (B2 covers that); or a violation confined to a region the 400 log-uniform points miss.
- B5. The small-distance expansion (B14) against the remainder bound (B15) at $\epsilon = 10^{-1}$ down to $10^{-3}$, and the linear coefficient measured at $\epsilon = 10^{-5}$ in three configurations.
  Would have caught: a wrong linear coefficient, or a bound that fails.
  Would not catch: an error in the proof that yields a different but still valid bound.
  All 15 table calls raised scipy's roundoff `IntegrationWarning` (requested tolerance $\epsilon_{\mathrm{rel}} = 10^{-14}$, $\epsilon_{\mathrm{abs}} = 10^{-17}$, near machine precision). The mpmath values differ from scipy's by at most $2.7\times10^{-15}$. The bound margins are $5\times10^{-7}$ to $10^{-2}$, so the re-taken verdicts are unchanged. Three further warned calls belong to the slope lines; the slope printed at $\epsilon = 10^{-5}$ is from scipy, and its mpmath re-evaluation differs at the same $10^{-15}$ level (listed at the end of the output).
- B6. (i) Classical form (B16) and the erfc bound (B17) at $d/\sqrt{D\tau} = 2$–$66$, with a roundoff allowance of $10^{-14}|I_V|$. Four calls warned. Their mpmath values differ by at most $2.2\times10^{-16}$, and adding that to the printed $I_V - I_{\mathrm{cl}}$ leaves every case inside its window: for example $-1.11\times10^{-16} - 2.8\times10^{-17}$ against an allowance of $1.7\times10^{-15}$ at $d/\sqrt{D\tau} = 16.4$.
  Would have caught: a wrong classical form, a wrong sign of $I_{\mathrm q}$, or a violated erfc bound where the bound exceeds roundoff (the first two rows).
  Would not catch: an error common to `I_coulomb_quad` and `I_classical` (they share only numpy). For $d/\sqrt{D\tau} \ge 8$ the bound is below roundoff, so those rows test only $I_V = I_{\mathrm{cl}}$ to roundoff.
  (ii) Through-nucleus asymptotics (B19), now with a pass criterion. The bracket difference decays as $\approx 1/(4\kappa^2)$, from $2.6\times10^{-2}$ at $\kappa = 3$ to $2.5\times10^{-7}$ at $\kappa = 1000$.
  Would have caught: a wrong constant $\gamma_{\mathrm E}/2 + \ln2$ (hence a wrong cited $\psi(\tfrac12)$), or a wrong power of the logarithm.
  Would not catch: anything about the subleading term, which is observed but not claimed.
  (iii) New in round 2 (F1.2(1)). The closed form (B16) against adaptive quadrature of $\int_0^1dt/|\mathbf x + t\boldsymbol\Delta|$ in four configurations, printing the round-1 intermediate numerator and denominator. In the same-ray case $|\mathbf x'| < |\mathbf x|$ they are $1.4\times10^{-17}$ and $0$, i.e. $0/0$ in floating point, while (B16) agrees with the quadrature exactly.
  Result: 1 of 4 failed. The case $\mathbf x' = 10^{-6}\mathbf x$ differs by $4.8\times10^{-12}$ against the tolerance $10^{-12}$. I report it as a failure and did not change the check. The diagnostic `diag_b6iii.py` (below) computes the exact value in two independent ways with mpmath at 50 digits, which agree to $10^{-45}$. It shows that the inaccurate side is the reference (scipy `quad`, relative error $5.3\times10^{-12}$, on an integrand that is nearly log-singular at $t = 1$). The code under test, `I_classical`, is off by $4.8\times10^{-13}$, the result of cancellation in $S - \delta = 2\times10^{-6}\,r$. The diagnostic also shows the cancellation-free form $S - \delta = 2(rr' + \mathbf x\cdot\mathbf x')/(S + \delta)$ (error $10^{-16}$). `I_classical` is used only in these checks; the production far-field branch uses its own log1p form in a regime with no such cancellation, and is checked by C4.
  Would have caught: an error in (B16) in the collinear configurations.
  Would not catch: an error in the split (B5) $\to I_{\mathrm{cl}} + I_{\mathrm q}$ itself, which (i) covers.
- B7. New in round 2, as evidence for Open question 7. At fixed $\mathbf x' = (2, 0.5, -0.3)\sqrt{D\tau}$, the symmetrised slope tends to $q^2/2D$ with deviation $-4\times10^{-6}$ to $-6\times10^{-6}$ at $\epsilon = 10^{-5}$, decreasing linearly in $\epsilon$. All 24 calls at $\pm\mathbf x$ (12 direction–$\epsilon$ pairs) and the call at $\mathbf x = 0$ raised the roundoff warning, so every printed value was recomputed with mpmath, as marked with $*$.
  Would have caught: a one-argument cusp coefficient different from $q^2/2D$ at this $\mathbf x'$.
  Would not catch: a different behaviour at other $\mathbf x'$ or directions not tested, or a correction such as $|\mathbf x|^2\ln|\mathbf x|$ that is invisible at this precision. It is evidence, not a proof.

Warnings summary: 47 calls of the code under test warned (B5: 18, B6: 4, B7: 25), all with the same message (roundoff prevents the requested tolerance). The largest difference between scipy and mpmath(30) is $2.7\times10^{-15}$, and mpmath(30) and mpmath(40) agree to $\le 8\times10^{-31}$. No warnings were raised in B1–B4, including the check side of B2.

{{FILE:code/slice_kernel.py}}

{{FILE:code/check_b.py}}

Output (round-3 re-run; identical to round 2 except the last column, t[s], of the B2 table, which is the wall-clock time of the direct quadrature):

{{FILE:out/check_b.out}}

Diagnostic for the B6(iii) failure:

{{FILE:code/diag_b6iii.py}}

{{FILE:out/diag_b6iii.out}}

Code changes since round 1, all made in round 2 (the diffs were regenerated in round 3 from the byte-identical round-3 files): `check_b.py` (the check), then `slice_kernel.py` (docstring only), then the syntax-tree comparison confirming that the executable code under test is unchanged. `ast_compare.py` reads the round-1 and round-2 trees by absolute path; that round 3 equals round 2 byte for byte is checked by `compare_r3.py` (§4.10).

{{FILE:out/diff_check_b_r2.txt}}

{{FILE:out/diff_slice_kernel_r2.txt}}

{{FILE:code/ast_compare.py}}

{{FILE:out/ast_compare.out}}

### 4.4 Checks of the partial-wave reduction (c)

`check_c_kernel.py` [N], revised in round 2 for F1.3: NaN guards everywhere, a pass criterion for C3, and C2 reporting the combined criterion of C1 next to the plain one. The diff is given after the output.

- C1 (free kernel, $V = 0$). Compares the code's (C6) with the image form ($l = 0$), with the exact modified-spherical-Bessel form, and with a direct 4000-point $\mu$-quadrature of (C4).
  [R] The identity $\int_{-1}^1e^{z\mu}P_l(\mu)\,d\mu = 2i_l(z)$ behind the Bessel form is uncited (round 2: tagged [R] directly, audit F1.4(1); R13). It is cross-checked here against the direct $\mu$-sum, which agrees to $10^{-12}$ wherever there is no cancellation.
  Pass criterion: $|\Delta K_l| \le 10^{-8}|K_l|$ or $\le 10^{-12}K_0$.
  Would have caught: errors in the prefactor $(4\pi D\tau)^{-1/2}$, in the $v$-substitution, or in the Legendre argument $1 - 2D\tau v/rr'$.
  Would not catch: anything that involves $I_V$, or an error in scipy's `eval_legendre`, which only the direct side uses.
- C2 (Coulomb kernel). Compares (C6) with the direct definition (C4): explicit 3D vectors and $I_V$ at each of 1500 $\mu$-nodes, with no $v$-substitution and no use of (C7).
  Result: 0 of 24 failures under the combined criterion; 2 of 24 under the plain relative criterion. Those two are $l = 2$ entries at $r, r' \le 0.05$, of size $10^{-7}K_0$, differing by $7\times10^{-14}K_0$: cancellation. With $n_\varphi = 64$ the code under test is off by $4\times10^{-7}$ near the nucleus, which is why production uses $n_\varphi = 192$ and tests $128$.
  Would have caught: an error in (C7), in the $v$-substitution with nonzero $I_V$, or in the $\varphi$-quadrature of the radial-kernel code.
  Would not catch: an error in the Gauss–Legendre implementation of (B7). The reference side computes $I_V$ with the module's own `I_coulomb_gl`, so a defect common to `I_coulomb_gl` and `radial_kernels`' $\varphi$-quadrature would pass; B2 tests (B7) against the definition independently.
- C3. Reconstruction of $w$ from (C2) with 31 partial waves at four angles, now with a pass criterion ($10^{-10}$). Observed $\le 6\times10^{-13}$.
  Would have caught: a wrong $(2l+1)/4\pi$ or a wrong $w_l = K_l/rr'$.
  Would not catch: an error common to $K_l$ and $w$ through `I_coulomb_gl`, which both sides use for $I_V$; or an error in `eval_legendre` that is consistent in both directions of the projection.
- C4. The far-field closed-form branch against the $\varphi$-quadrature branch of `radial_kernels`, on 120 far pairs at two $\tau$: $\le 3.9\times10^{-16}$.
  Would have caught: an error in the far-field replacement of $I_V$ or in its switch criterion.
  Would not catch: errors in the code the two branches share (the $v$-quadrature, the prefactor, the Legendre projection); C1–C3 and the control cover those.

{{FILE:code/check_c_kernel.py}}

Output (round-3 re-run; identical to round 2):

{{FILE:out/check_c_kernel.out}}

Code changes since round 1 (made in round 2; diff regenerated in round 3):

{{FILE:out/diff_check_c_kernel_r2.txt}}

### 4.5 Exact hydrogen functions

`hydrogen_exact.py` [N] verifies symbolically that the six radial functions satisfy the radial equation with $E_n = -1/2n^2$ and are normalised. A 1 % wrong energy fails the same test. It also gives $|\psi_{ns}(0)|^2 = 1/\pi n^3$, $R_{n0}'(0)/R_{n0}(0) = -1 = -q^2/2D$ (printed as `R'(0)/R(0)`; the cusp relation of §3.2.4), and $\langle r^{-4}\rangle_{21,31,32}$.
- [A] `positive=True` for $r$: $r$ is a radial coordinate.
- It would not catch a wrong sign convention in $H$, but the given $E_n$ fixes $H = -\tfrac12\nabla^2 - 1/r$.

{{FILE:code/hydrogen_exact.py}}

Output (round-3 re-run; identical to rounds 1 and 2):

{{FILE:out/hydrogen_exact.out}}

### 4.6 Control for (c): the same code with a potential of known spectrum

`check_c_controls.py` [N] runs `build_matrices` unchanged with $V = \tfrac12|\mathbf y|^2$ ($D = \tfrac12$), at $\tau = 1/2, 1/8, 1/32$. Each $\tau$ is run with three grid/box settings. The top three eigenvalues of $\mathcal K_0, \mathcal K_1, \mathcal K_2$ are compared with (C14). Tolerance $10^{-10}$; observed $\le 6\times10^{-14}$ in all 27 cases. A deliberately mislabelled comparison ($l = 1$ numerics against the $l = 0$ exact value) differs by $12\%$.
- It would have caught: an error in the normalisation of $K_l$; an error in the $v$-substitution or in (C7) (for a nonzero smooth $I_V$); an error in the $\varphi$-quadrature of $I_V$; an error in the Nyström weights; a wrong eigenvalue ordering; a wrong $l$ assignment.
- It would not catch: errors in the Coulomb average $\langle V\rangle$ (covered by B1–B2); resolution of the Coulomb cusp near $r = 0$ (covered by C2 and the F128/G10/G12 variants); the far-field branch, which is not used for this potential (covered by C4); box effects of long-range tails, since the oscillator is confined (covered by B60/B70).
- As a by-product, the oscillator's own approximation error is of order $\tau^2$. $E_0(\tau) - 3/2 = 9.4\times10^{-4}$ at $\tau = 1/8$ and $6.0\times10^{-5}$ at $\tau = 1/32$, close to the smooth-potential estimate $(1/24)\langle r^2\rangle\tau^2$, i.e. $9.8\times10^{-4}$ and $6.1\times10^{-5}$. This is not a pass/fail item.

{{FILE:code/check_c_controls.py}}

Output (round-3 re-run; identical to rounds 1 and 2):

{{FILE:out/check_c_controls.out}}

### 4.7 Production runs for (c)

`run_spectrum.py` (main study: 7 configurations × 9 values of $\tau$) and `run_spectrum_small.py` (extension: 5 configurations × 6 values of $\tau$, plus two overlap runs) were re-run unchanged in round 3. `compare_runs.py` [N] compares the records in `../out` with the round-1 data behind the frozen Tables 1–7. In this run `../out` is the round-3 directory; the label "round-2" in the script's printed lines dates from when it was written, and the frozen script was not edited. Result: 95 records, 916 eigenvalues, all bitwise identical, together with identical node counts, grid sizes and Rayleigh quotients. `compare_r3.py` (§4.10) also compares every record with round 2.
- Would have caught: any change in the computation since round 1, nondeterminism, or a corrupted data file.
- Would not catch: anything about correctness. It shows reproducibility only; correctness rests on §§4.3–4.6 and the convergence study (Table 5).

{{FILE:code/run_spectrum.py}}

{{FILE:out/run_spectrum.log}}

{{FILE:code/run_spectrum_small.py}}

{{FILE:out/run_spectrum_small.log}}

{{FILE:code/compare_runs.py}}

{{FILE:out/compare_runs.out}}

### 4.8 Analysis scripts

`analyze.py` (main study), `analyze_small.py` (merged with the extension), `analyze_extrap.py` (Aitken extrapolations) and `make_tables.py` (the tables of §3.4) [N]. All were re-run on the round-3 data. All four outputs are identical to round 2, and the outputs of the first three are also identical to round 1. `make_tables.py` differs from round 1 only in captions and headers (round 2, F1.6), and every data row is identical.

Coverage notes:
- Node-count assertions (all scripts). Would have caught a mislabelled state. Would not catch a wrong eigenvalue that happens to have the right node count.
- Inequality checks in `analyze.py` T8, now NaN-guarded: $E_{1s}(\tau) \ge -\tfrac12$ in 63 runs, minimum margin $8.4\times10^{-4}$; Rayleigh bound in 189 cases. Would have caught a kernel computed too large (1s), or an eigensolver ordering error. Would not catch an error that leaves $E_{1s}$ above $-\tfrac12$ and the eigensolver consistent; the Rayleigh bound holds for any symmetric matrix (§3.3.4).
- Local exponents, fits and tables. These are arithmetic on stored eigenvalues, and their uncertainties assume that $\Upsilon$ bounds the numerical error. Would not catch a systematic error shared by every convergence variant (R9). Such an error would bias the small-$\tau$ exponents, where $\Delta E$ is smallest.
- Aitken extrapolations. They assume geometric convergence of the sequence (R7). Would not detect a change of asymptotic behaviour (for example a logarithm) below the smallest computed $\tau$.
- Descriptive model fits (`analyze_small.py`). None fits within $\Upsilon$; residuals are $10^5$–$10^8\,\Upsilon$, i.e. 1–14 % of $\Delta E$. That is why the order is reported from local exponents and not from these fits.

{{FILE:code/analyze.py}}

{{FILE:out/analyze_9tau.out}}

{{FILE:code/analyze_small.py}}

{{FILE:out/analyze_small.out}}

{{FILE:code/analyze_extrap.py}}

{{FILE:out/analyze_extrap.out}}

{{FILE:code/make_tables.py}}

{{FILE:out/make_tables.out}}

Code changes since round 1 (made in round 2; diffs regenerated in round 3):

{{FILE:out/diff_analyze_r2.txt}}

{{FILE:out/diff_analyze_small_r2.txt}}

{{FILE:out/diff_make_tables_r2.txt}}

### 4.9 Round-3 run log

Every run made in round 3, in order, with its outcome. The round-2 run log is in `answer-2.md` §4.9. The two production scripts ran on one core in the background while the checks ran on the other. Wall-clock times therefore differ from round 2: in the two production logs and in the t[s] column of the B2 table in `check_b.out`. Nothing else differs.

| script | outcome |
|---|---|
| `run_spectrum.py`, `run_spectrum_small.py` | 95 records; identical to rounds 1 and 2 apart from timings (`compare_runs.py`, `compare_r3.py`) |
| `check_a.py` | identical to round 2 (and to round 1's run 2); 0 failures |
| `hydrogen_exact.py` | identical to rounds 1 and 2 |
| `check_c_controls.py` | identical to rounds 1 and 2; 0 of 27 failures |
| `check_c_kernel.py` | identical to round 2: C1 0 failures; C2 0 of 24 under the combined criterion (2 of 24 plain, cancellation); C3 0 of 4; C4 pass |
| `check_b.py` | identical to round 2 apart from the B2 wall-clock column t[s]: B1–B5 and B7 pass; B6(i), (ii) pass; B6(iii) fails 1 of 4 ($4.8\times10^{-12}$ against $10^{-12}$), the same case as in round 2, with the reference side shown to be the inaccurate one (R18); 47 warned calls, all within $2.7\times10^{-15}$ of mpmath |
| `diag_b6iii.py` | identical to round 2 |
| `ast_compare.py` | identical to round 2 (it compares the round-1 and round-2 trees) |
| `diff -u` of the six scripts changed in round 2 against round 1 | identical to round 2 |
| `analyze.py`, `analyze_small.py`, `analyze_extrap.py`, `make_tables.py` | identical to round 2 |
| `compare_runs.py` | 0 failures |
| `compare_r3.py`, run 1 | 1 failure: `check_b.out` lines 14–21 differ only in the B2 column t[s], a wall-clock time that the run-1 normalisation did not remove (§4.10) |
| `compare_r3.py`, run 2 (normalisation extended to that column) | 0 failures |
| `lint_doc.py` on `answer-2.md` (positive control) | 4 defects: exactly the three items of F2.1 |
| `lint_doc.py` on `answer-3.md` | 0 defects |

### 4.10 Round-3 checks: reproducibility and presentation

Two checks are new in round 3. Neither touches the physics.

`compare_r3.py` [N] establishes that round 3 is a re-run of the same computation. (1) Every script of round 2 is byte-identical (SHA-256) in round 3. (2) Every round-2 log has a round-3 counterpart with identical content. The only normalisation is the removal of wall-clock times: the time fields of the two production logs and, from run 2 on, the t[s] column of the B2 table in `check_b.out`. (3) Every spectrum record equals the round-2 and the round-1 record in every field except the two timing fields; eigenvalues and Rayleigh quotients are compared bitwise.
- Would have caught: an edit to any script between rounds; nondeterminism; a missing, truncated or corrupted log; a change in the regenerated diffs.
- Would not catch: anything about correctness, since an error present in both rounds passes; a difference confined to the removed timing fields.

Run 1 failed. It normalised only the production logs, and `check_b.out` differed in lines 14–21. Every differing line differs only in its last field, the t[s] column of B2, which `check_b.py` fills with `time.time()` around the direct quadrature. All numerical columns of those lines are identical. I extended the normalisation to that one column and re-ran. This changes the check, not anything it checks, and it removes nothing but a wall-clock time. Run-1 output, then the change, then the final script and its run-2 output:

{{FILE:out/compare_r3_run1.out}}

{{FILE:out/diff_compare_r3_run1_run2.txt}}

{{FILE:code/compare_r3.py}}

{{FILE:out/compare_r3.out}}

`lint_doc.py` [N] is the presentation check on the assembled document, extended in round 3 for audit finding F2.1. It keeps the round-2 checks (equation references, underscores outside math, bars inside table math) and adds four. L1 flags fenced blocks whose content occurs twice. L2 flags backslashes in prose outside math and code, except an escaped bar in a table row. L3 flags symbols retired in round 2 outside their history contexts, which are the symbol-table rows that mention round 2 and the response sections §10 and §11. L4 flags repeated prose paragraphs. Any defect gives exit status 1. In round 2 the lint printed the hits of retired symbols, and I read them by eye; L3 now separates the intended history mentions from real uses mechanically.
- Would have caught: each of the three F2.1 items. The positive control on `answer-2.md` finds exactly those three and nothing else (4 counts, because the escaped quote occurs twice).
- Would not catch: a single-letter symbol ($R$, $s$, $u$, $m$, $P$, $C$, $\gamma$, $\theta$, $\kappa$) reused in a retired meaning, because those letters keep other meanings and only a reader can tell which is meant; two copies of a block that differ in one character; a backslash error inside math.

{{FILE:lint_doc.py}}

Output on `answer-2.md` (positive control):

{{FILE:out/lint_answer2.out}}

Output on `answer-3.md`:

{{FILE:out/lint_answer3.out}}

---
