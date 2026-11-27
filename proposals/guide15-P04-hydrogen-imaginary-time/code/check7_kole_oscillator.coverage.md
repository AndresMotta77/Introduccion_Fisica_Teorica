# Coverage — check7_kole_oscillator.py

Would have caught:
- A misreading of the Kole–De Raedt slice weight: the four rows of their Table I (harmonic oscillator, both approximants and the exact value) are reproduced to five decimals from our own derivation of the bridge-averaged potential, tau/6 (x^2 + x x' + x'^2 + tau/2).
- Dropping the bridge-variance constant (mutant): the m = 1 Jensen energy then falls to 0.1 instead of 1.76667, and is rejected.
- A wrong direction of the bounds: in every row the primitive energy lies below the exact one and the Jensen energy above it.

Would not have caught:
- Anything specific to the Coulomb potential. The oscillator is smooth, so the primitive approximant is finite here; the check only confirms the construction and the bracketing on a case where both can be done in closed form.
- Monte Carlo issues: everything here is a Gaussian integral evaluated exactly through circulant eigenvalues.
- The published table was read through a summarising fetch of the arXiv text; if that transcription were wrong in the same way as our derivation, agreement would be spurious. The exact values (1/2) coth(beta/2) are independent of both.

Extra output: both approximants converge as 1/m^2 at beta = 10 (errors 6.2e-4 and 6.0e-4 at m = 100, 6.9e-5 at m = 300), with opposite signs, so their average converges much faster, as the paper remarks.
