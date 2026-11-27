# Coverage — check1_primitive_divergence.py

Would have caught:
- A claim that the local radial integral of the primitive bead weight, int r^2 exp(dtau/r) dr near r = 0, converges for some dtau > 0 (sympy limit and 50-digit quadrature both show it does not).
- An error in the elementary lower bound (a^3/6) ln(1/delta) used in the proof.
- A check that cannot tell attraction from repulsion: the repulsive mutant exp(-a/r) converges, as it must.
- A wrong closed form for the Gaussian average E[1/|x + xi|] = erf(|x|/sqrt(2s))/|x| (tested against direct sampling that does not use the formula, 12 cases, |z| <= 2.1).
- A wrong value of the bridge-averaged potential at the origin, -sqrt(2 pi / tau) (and a mutant that drops sqrt(2/pi) is rejected).

Would not have caught:
- Anything about the multi-bead statement beyond one bead: the claim that the full N-bead projected amplitude diverges rests on the analytic proof in the proposal, not on this script.
- The Khasminskii argument for finiteness of the continuum Feynman–Kac weight; only its input bound (2 sqrt(2t/pi)) is recomputed.
- Whether the Jensen (Kole–De Raedt) slice weight converges to the exact density matrix as N grows. Not tested here; that is research question RQ3.
- The large-r check of V_eff is nearly trivial (erf argument >= 7); it confirms the formula reduces to -1/r, not that it is accurate at intermediate r.

Assumptions: a = dtau > 0; Hartree units; Brownian bridge with variance u(tau - u)/tau per component (hbar = m = 1). Inputs come from the problem statement, not from intermediate results of the proposal.
