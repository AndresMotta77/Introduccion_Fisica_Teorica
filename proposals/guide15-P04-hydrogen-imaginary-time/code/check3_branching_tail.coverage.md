# Coverage — check3_branching_tail.py (and the addendum check3b_tail_prefactor.py)

Would have caught:
- A tail of the one-step branching factor that decays faster than (ln W)^(-3) (fitted slopes -3.01 naive dtau = 0.2, -3.5 naive dtau = 0.1 over a sparse window, -2.8 Gaussian guide).
- A cusp-correct guide producing any weight above its analytic bound exp(dtau (E_T - min E_L)) (none in 5e7 samples).

Would not have caught:
- Population dynamics: walkers are drawn from the dtau -> 0 density, so correlations between steps, population control and the Metropolis step of a production code are absent.
- The exact prefactor of the tail. With the first prediction (both step endpoints at density rho(0)) the sampled tail of the naive case sat 15–20 % below it. The addendum check3b computes the end-point density rho'(0) and the refined prediction then agrees within about 5–10 % for the naive case at dtau = 0.2. For the Gaussian guide the refined ratio drifts from 0.8 to 1.25 across ln W in [1, 12]; that residual is not explained and is recorded as an open item, not fixed.
- check3_branching_tail.py was not edited after it ran; the refinement lives in the separate addendum.

Assumptions: E_T = E_0 = -1/2; walker density at the nucleus taken from exact formulas for Phi_0 and Psi_T Phi_0.
