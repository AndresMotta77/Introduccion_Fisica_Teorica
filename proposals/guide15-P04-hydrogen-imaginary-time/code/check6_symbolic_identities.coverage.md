# Coverage — check6_symbolic_identities.py

Would have caught: an algebra slip in any of the twelve hand derivations listed in the script header (local energies, the importance-sampled DMC equation in full 3D with generic Psi, Phi, V, the free kernel, the Gaussian average of 1/|y|, the arcsine integral, the truncated-potential shift, the Kustaanheimo–Stiefel energy algebra, the Hardy bound, the 1s moments and the wrong-measure value, and the second-order cancellation in the extrapolated estimator).

Would not have caught: the operator identity Laplacian_u = 4 r Laplacian_x behind the Kustaanheimo–Stiefel map, which is quoted, not derived (S9 checks only the algebra after it); any step of the divergence proof or of the Khasminskii argument, which are inequalities, not identities; whether the identities are the right ones to use.

History: the first run reported S6b and S6c as failures with residual 1 - erf(z) - erfc(z), which is identically zero; sympy had not rewritten erfc. The report function was changed to rewrite erfc in terms of erf before simplifying, and the script was re-run. The recorded output is from the re-run.
