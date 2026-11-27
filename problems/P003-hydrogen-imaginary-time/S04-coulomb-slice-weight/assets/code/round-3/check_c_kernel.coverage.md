Coverage note, copied verbatim from answer-3 (= final.md) §4.4 (the text before the first code listing of that subsection).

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
