Coverage note, copied verbatim from answer-3 (= final.md) §4.3 (the text before the first code listing of that subsection).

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
