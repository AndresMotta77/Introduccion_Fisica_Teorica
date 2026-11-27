# Coverage — check13_short_beads.py

Would have caught: an algebra slip in the discretisation on slide 5 of the five-minute deck (one slice of the kinetic term becoming |r_{k+1} - r_k|^2 / (2 dtau)); a discretisation that does not reproduce the integrals for a smooth path (kinetic and potential sums tested against quadrature for N = 10, 100, 1000); and a wrong factorisation of e^{-S_E} into spring and bead factors.

Would not have caught: the subtlety that typical paths in the path integral are not smooth, so the kinetic sum has no finite limit on them (the docstring notes this; the slide's approximation sign refers to smooth paths, which is the standard heuristic); anything in the slide text.

History: run once; the recorded output is from that run.
