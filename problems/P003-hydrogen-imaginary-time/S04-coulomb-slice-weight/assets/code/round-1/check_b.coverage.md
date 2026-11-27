Coverage note, copied verbatim from answer-1 §4.3 (the text before the first code listing of that subsection).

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
