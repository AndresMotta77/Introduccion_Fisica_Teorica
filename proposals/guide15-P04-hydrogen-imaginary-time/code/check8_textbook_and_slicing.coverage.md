# Coverage — check8_textbook_and_slicing.py

Would have caught: an algebra slip in the textbook solution written out in Section 2 (reduction to u = rR, the derivative of the ansatz rho^(l+1) e^(-rho) v, the resulting equation for v, the series recursion, five explicit states n = 1, 2, 3 and their <r>, the n^2 degeneracy count); in the commutator [V,[T,V]] = |grad V|^2 used in Section 3; in the Brownian-bridge marginal and the integral that gives the Kole–De Raedt oscillator weight (Section 5); and in the continuum limit of the spring term.

Would not have caught: the termination argument (that a non-terminating series makes u grow like e^rho) beyond the recursion itself; whether the textbook locators are right (checked separately against tables of contents); anything numerical.

History: the first run reported T10 as a failure because sympy does not simplify log(exp(...)) symbolically. The check was rewritten to compare the exponents and the prefactors directly, and re-run; the recorded output is from the re-run.
