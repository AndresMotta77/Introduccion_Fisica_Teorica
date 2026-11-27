## 4. Verification

### 4.1 Self-check battery

1. Dimensions. With $\hbar = 1$:
   - $\sigma^2 = 2Du(\tau-u)/\tau$ has units $[EL^2][E^{-1}] = L^2$, so (A6) is a density in $L^{-3}$.
   - $q^2\sqrt{\tau/D}$ has units $[EL]\,[E^{-1}]^{1/2}/[EL^2]^{1/2} = 1$, so (B7)–(B11) are dimensionless, as $I_V$ must be.
   - $(q^2/2D)|\mathbf x|$ has units $[EL]/[EL^2]\cdot L = 1$, consistent in (B14). In (B15), $\rho_x, \rho_\Delta$ are dimensionless.
   - $q^2\tau/|\mathbf x|$ in (B13), (B16), (B19) is dimensionless.
   - $K_l$ in (C6) carries $(4\pi D\tau)^{-1/2}$, an inverse length, as a kernel on $L^2(dr)$ must. The HO quantities in (C12)–(C14): $\alpha, \beta$ are inverse squared lengths and $\mathcal N\lambda_0^3$ is dimensionless.
   - $E_{nl}(\tau) = -\ln\lambda/\tau$ is an energy.
   All consistent.
2. Limiting cases.
   - $\tau \to 0$: $|I_V| \le q^2\sqrt{\pi\tau/D} \to 0$ and $w \to \rho_0 \to \delta$. The data give $E_{nl}(\tau) \to E_n$ (Table 7).
   - $D \to \infty$: $I_V \to 0$, the free limit.
   - $D \to 0$ at fixed $\mathbf x, \mathbf x'$ off the nucleus: $z \to \infty$ in (B7) and $I_V \to I_{\rm cl}$, the classical straight-line action (B16).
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
   - $|\boldsymbol\Delta| \to 0$ in (B16): log1p form.
   - Exchanges of limit and integral: Tonelli (non-negative integrands) in (B1); dominated convergence with explicit majorants for continuity, for $F'(c)$, and in (B19).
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
  Run 1 failed 2 of 12 cases, the two closest to the end points: adaptive quadrature saw only half of a peak of width $5\times10^{-4}$ that sat on a break point. I changed the check, not the derivation: break points at multiples of the widths $\sqrt{2Du}$, $\sqrt{2D(\tau-u)}$ of the individual free kernels, which are properties of the problem data, not of the claimed result. Run 2 passes all 12 at $\le 8\times10^{-14}$. The run-1 code diff and run-1 output are reproduced below.
- A3 (sampled paths). Free Brownian paths with Gaussian increments of variance $2D\,dt$ per component (the definition of $\rho_0$), started at $\mathbf x$ and weighted by $\rho_0(\mathbf W(u),\mathbf x';\tau-u)$. The weight is the exact conditional endpoint density by the Markov property, so this does not use the completed square. Tests the 3D mean and the full $3\times3$ covariance at five times. Seed 20261113, $4\times10^5$ paths.
  It would have caught errors of order $1\%$: a factor-2 error in $\sigma^2$ gives $z = 277$.
  It would not catch errors below the statistical resolution: the standard errors are $0.2$–$1\%$ (effective sample size $2\times10^4$–$3\times10^5$).

{{FILE:code/check_a.py}}

Output (run 2):

{{FILE:out/check_a.out}}

Run 1: the change to the check (diff), then the run-1 output.

{{FILE:out/diff_check_a.txt}}

{{FILE:out/check_a_run1_FAILED.out}}

### 4.3 Checks of part (b)

The code under test is `slice_kernel.py`: (B7) by adaptive and by Gauss–Legendre quadrature, (B13), (B16), and the radial kernel (C6) used in (c). The checks are in `check_b.py`. [N]

- B1. Tests Lemma 2 (equation (B3)) against a tensor Gauss–Legendre quadrature in spherical coordinates centred on the nucleus, and against Monte Carlo, at $|\mathbf m|/\sigma \in \{0, 0.01, 0.3, 1, 2.5, 5\}$ in random directions. Tolerances: $10^{-9}$ for quadrature, $5\sigma$ for Monte Carlo.
  It would have caught a wrong prefactor or a wrong argument scaling (e.g. $|\mathbf m|/\sigma$ in place of $|\mathbf m|/\sqrt2\sigma$).
  It would not catch a misuse of the lemma downstream; B2 covers that.
  [A] Truncation of the radial range at $|\mathbf m| + 12\sigma$.
- B2 (the main check of (b)). Starts from the definition (0.1) with raw free kernels and $1/|\mathbf y| = (2/\sqrt\pi)\int_0^\infty e^{-k^2|\mathbf y|^2}dk$, which factorises the $\mathbf y$-integral into three one-dimensional integrals of raw kernels. Then adaptive quadrature in $k$ and in $u$ ($u = \tau(1-\cos\phi)/2$, a change of variable only). Eight points: the origin; one end point on the nucleus; both end points within $0.05\sqrt{D\tau}$; a segment through the nucleus; generic; far ($\sim 7\sqrt{D\tau}$); hydrogen at $\tau = 1/2$; very near the nucleus with generic $D, q, \tau$. Tolerance $10^{-7}$; observed agreement $\le 2\times10^{-13}$ (quad) and $\le 10^{-8}$ (Gauss–Legendre with 200 nodes, worst very near the nucleus).
  It would have caught any error in (A6)–(A7), in Lemma 2, in the substitutions (B5)–(B7), or in the prefactor $\tfrac12q^2\sqrt{\tau/D}$. The negative control (variance doubled in (B7)) is off by $11.5\%$.
  It would not catch an error in the Gaussian representation of $1/r$ (an elementary identity) or an error shared by both sides. They share no code: `I_direct` uses only the constant $\sqrt\pi$ from the module.
- B3. Tests the diagonal closed form (B13), and with it Craig's identity (B12), against (B7) for $|\mathbf x|/\sqrt{D\tau}$ from $10^{-4}$ to $20$. It does not test (B7) itself; B2 does.
- B4. Value at the origin (B10) for three parameter sets, and the bound (B11) on 400 random points. A consistency check of (B10)–(B11) with (B7).
- B5. The small-distance expansion (B14) against the rigorous remainder bound (B15) at $\epsilon = 10^{-1}$ down to $10^{-3}$, and the measured linear coefficient at $\epsilon = 10^{-5}$ in three configurations.
  It would have caught a wrong linear coefficient or a bound that fails.
  It would not catch an error in the proof that happens to give a valid but different bound.
  Run 1: the coefficient sub-check at $\epsilon = 10^{-5}$ printed $\approx 0$ instead of $q^2/2D$. The adaptive quadrature in `I_coulomb_quad` never sampled the end-point feature at $\varphi \sim 10^{-5}$ and returned $I_V(0,0)$. I changed the code under test, and only its adaptive break points (at $\varphi \sim |\mathbf x|/\sqrt{D\tau}$ and $\pi - |\mathbf x'|/\sqrt{D\tau}$, problem data); the diff is below. Run 2 gives $2.56756757$ against $q^2/2D = 2.56756757$. The remainder table at $\epsilon \ge 10^{-3}$ was unaffected and is identical in both runs.
- B6. (i) Classical form (B16) and the erfc bound (B17) at $d/\sqrt{D\tau} = 2$–$66$. Run 1 flagged 3 of 5 as violations where $I_V - I_{\rm cl} = -1.7\times10^{-16}$, below roundoff; the check had no roundoff allowance. I changed the check (allowance $10^{-14}|I_V|$); run 2 passes 5 of 5. (ii) Through-nucleus asymptotics (B19): the bracket difference decays as $\approx 1/(4\kappa^2)$ ($2.6\times10^{-2}$ at $\kappa = 3$, $2.5\times10^{-7}$ at $\kappa = 1000$). This confirms the constant $\gamma/2 + \ln2$, and with it the cited value of $\psi(\tfrac12)$.

{{FILE:code/slice_kernel.py}}

{{FILE:code/check_b.py}}

Output (run 2, code as listed):

{{FILE:out/check_b.out}}

Run 1. Code changes between runs: the check (diff 1) and the code under test (diff 2). The far-field branch in `radial_kernels` (used only in (c)) was added before run 2 as well. It does not affect any function used by `check_b.py` and is checked separately (C4). Then the run-1 output.

{{FILE:out/diff_check_b.txt}}

{{FILE:out/diff_slice_kernel_quadfix.txt}}

{{FILE:out/check_b_run1_PARTFAIL.out}}

### 4.4 Checks of the partial-wave reduction (c)

`check_c_kernel.py`. [N]

- C1 (free kernel, $V = 0$). Compares the code's (C6) with the image form ($l = 0$), with the exact form $2\pi rr'(4\pi D\tau)^{-3/2}e^{-(r^2+r'^2)/4D\tau}\,2i_l(rr'/2D\tau)$, and with a direct 4000-point $\mu$-quadrature of (C4).
  It would have caught errors in the prefactor $(4\pi D\tau)^{-1/2}$, in the $v$-substitution, or in the Legendre argument $1 - 2D\tau v/rr'$.
  It would not catch anything that involves $I_V$.
  Run 1 failed: $l = 2$ at $r, r' = 0.01, 0.02$, relative $3\times10^{-5}$. The diagnosis (`diag_c.py`, below) showed cancellation in the reference: the direct $\mu$-sum is 100 times worse than (C6) against the Bessel form, in an entry that is $10^{-8}$ of $K_0$. I changed the check (Bessel reference, plus an absolute criterion of $10^{-12}K_0$).
  [S] The identity $\int_{-1}^1e^{z\mu}P_l(\mu)d\mu = 2i_l(z)$ behind the Bessel form is not cited. It is cross-checked here against the direct $\mu$-sum, which agrees to $10^{-12}$ wherever there is no cancellation. Treat it as [R]; it serves only as a reference value.
- C2 (Coulomb kernel). Compares (C6) with the direct definition (C4): explicit 3D vectors $\mathbf x = r\hat{\mathbf z}$, $\mathbf x' = r'(\sin\gamma, 0, \cos\gamma)$, and $I_V$ from the vector form (B7) at each of 1500 $\mu$-nodes. This avoids both the $v$-substitution and (C7).
  It would have caught an error in (C7), in the $v$-substitution with nonzero $I_V$, or in the $\varphi$-quadrature of the code.
  Runs 1–2: with $n_\varphi = 64$ the code is off by $4\times10^{-7}$ at $r = 0.02$, $r' = 0.05$, because the $\varphi$-quadrature is under-resolved near the nucleus. This is a real limitation of the code under test, which is why production uses $n_\varphi = 192$ and varies it (F128). At $n_\varphi = 256$, the 2 of 24 reported failures are $l = 2$ entries at $r, r' \le 0.05$. They are $10^{-7}$ of $K_0$ and the two sides differ by $7\times10^{-14}K_0$: the same cancellation as in C1.
- C3. Reconstruction of $w$ from (C2) with 31 partial waves, to $\le 6\times10^{-13}$. This tests the factor $(2l+1)/4\pi$ and $w_l = K_l/rr'$.
- C4. The far-field closed-form branch against the $\varphi$-quadrature branch, on 120 far pairs at two $\tau$: $\le 4\times10^{-16}$.

Run 3 is the final, complete run of the listed script with the final `slice_kernel.py`. Runs 1 and 2 used the version before the far-field branch existed; that branch changes nothing in C1–C3 except one C2 pair ($r = 2.5$, $r' = 2.9$, $\tau = 1/8$), which now takes the far path and agrees to $2.9\times10^{-14}$, against $3.1\times10^{-14}$ before.

{{FILE:code/check_c_kernel.py}}

Output (run 3, final):

{{FILE:out/check_c_kernel.out}}

Diagnostic run between runs 1 and 2:

{{FILE:code/diag_c.py}}

{{FILE:out/diag_c.out}}

Change to the check between runs 1 and 2 (diff, which also shows the C4 block appended later), then the outputs of runs 1 and 2:

{{FILE:out/diff_check_c_kernel.txt}}

{{FILE:out/check_c_kernel_run1_FAILED.out}}

{{FILE:out/check_c_kernel_run2.out}}

### 4.5 Exact hydrogen functions

`hydrogen_exact.py` [N] verifies symbolically that the six radial functions satisfy the radial equation with $E_n = -1/2n^2$ and are normalised. A 1 % wrong energy fails the same test. It also gives $|\psi_{ns}(0)|^2 = 1/\pi n^3$, $R'(0)/R(0) = -1 = -q^2/2D$ (the cusp relation of §3.2.4), and $\langle r^{-4}\rangle_{21,31,32}$.
- [A] `positive=True` for $r$: $r$ is a radial coordinate.
- It would not catch a wrong sign convention in $H$, but the given $E_n$ fixes $H = -\tfrac12\nabla^2 - 1/r$.

{{FILE:code/hydrogen_exact.py}}

{{FILE:out/hydrogen_exact.out}}

### 4.6 Control for (c): the same code with a potential of known spectrum

`check_c_controls.py` [N] runs `build_matrices` unchanged with $V = \tfrac12|\mathbf y|^2$ ($D = \tfrac12$), at $\tau = 1/2, 1/8, 1/32$. Each $\tau$ is run with three grid/box settings. The top three eigenvalues of $\mathcal K_0, \mathcal K_1, \mathcal K_2$ are compared with (C14). Tolerance $10^{-10}$; observed $\le 6\times10^{-14}$ in all 27 cases. A deliberately mislabelled comparison ($l = 1$ numerics against the $l = 0$ exact value) differs by $12\%$.
- It would have caught: an error in the normalisation of $K_l$; an error in the $v$-substitution or in (C7) (for a nonzero smooth $I_V$); an error in the $\varphi$-quadrature of $I_V$; an error in the Nyström weights; a wrong eigenvalue ordering; a wrong $l$ assignment.
- It would not catch: errors in the Coulomb average $\langle V\rangle$ (covered by B1–B2); resolution of the Coulomb cusp near $r = 0$ (covered by C2 and the F128/G10/G12 variants); the far-field branch, which is not used for this potential (covered by C4); box effects of long-range tails, since the oscillator is confined (covered by B60/B70).
- As a by-product, the oscillator's own approximation error is of order $\tau^2$. $E_0(\tau) - 3/2 = 9.4\times10^{-4}$ at $\tau = 1/8$ and $6.0\times10^{-5}$ at $\tau = 1/32$, close to the smooth-potential estimate $(1/24)\langle r^2\rangle\tau^2$, i.e. $9.8\times10^{-4}$ and $6.1\times10^{-5}$. This is not a pass/fail item.

{{FILE:code/check_c_controls.py}}

{{FILE:out/check_c_controls.out}}

### 4.7 Production runs for (c)

`run_spectrum.py` (main study: 7 configurations × 9 values of $\tau$) and `run_spectrum_small.py` (extension: 5 configurations × 6 values of $\tau$, plus two overlap runs). Before these, one exploratory run, `timing.py`, was made at $\tau = 1/8$. It used an earlier `slice_kernel.py` without the far-field branch, with $R = 60$, $P = 0.5$, $m = 10$, $n_\varphi = 128$, $n_v = 48$. Its energies agree with REF to all printed digits ($E_{1s} = -0.49529226$, $E_{3d} = -0.05555521$). It is an independent cross-check of the far-field branch and of a different grid.

{{FILE:code/run_spectrum.py}}

{{FILE:out/run_spectrum.log}}

{{FILE:code/run_spectrum_small.py}}

{{FILE:out/run_spectrum_small.log}}

{{FILE:code/timing.py}}

{{FILE:out/timing.out}}

### 4.8 Analysis scripts

`analyze.py` (main study), `analyze_small.py` (merged with the extension), `analyze_extrap.py` (Aitken extrapolations) and `make_tables.py` (the tables of §3.4). [N]

The Aitken procedures assume geometric convergence of the extrapolated sequence. The printed increment ratios show to what extent that holds. This is a model assumption, listed in the Risk register.

The model fits at the end of `analyze_small.py` (three three-term forms with fixed exponents) are descriptive only. None fits to within the numerical uncertainty: residuals are $10^5$–$10^8\,u$, i.e. 1–14 % of $\Delta E$. That is why the order is reported from local exponents and not from these fits.

Run 1 of `analyze.py` divided $\ln\lambda$ by the dictionary key $\tau$ rounded to 12 decimals instead of the exact $\tau$, a relative error of up to $4\times10^{-12}$ in $E$ for irrational $\tau$. I found it when the $E - E_n$ values printed by `analyze.py` and `make_tables.py` differed in the seventh significant digit (3d, $\tau = 2^{-7/2}$). The fix is in the listed code. The changed output lines are given below; they differ at $\le 2\times10^{-12}$ and do not change any exponent at printed precision. An earlier run of `analyze_extrap.py`, before the drift lines in section (4) were added, printed numbers identical to those below.

{{FILE:code/analyze.py}}

{{FILE:out/analyze_9tau.out}}

Output lines changed by the rounded-$\tau$ fix (`diff run1 run2`):

{{FILE:out/diff_analyze_bugfix_output.txt}}

{{FILE:code/analyze_small.py}}

{{FILE:out/analyze_small.out}}

{{FILE:code/analyze_extrap.py}}

{{FILE:out/analyze_extrap.out}}

{{FILE:code/make_tables.py}}

{{FILE:out/make_tables.out}}

---
