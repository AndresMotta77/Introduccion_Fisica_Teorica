Coverage note, copied verbatim from answer-3 (= final.md) §4.2 (the text before the first code listing of that subsection).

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
