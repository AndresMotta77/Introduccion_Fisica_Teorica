# Coverage — check14_short_slides67.py

Would have caught: a wrong spring bound on slide 6 (tested on 100 000 random pairs in the unit ball); a sign error in the comparison boxes (the action of one bead going to minus infinity at the nucleus in the chain, the textbook energy estimate going to plus infinity); a Kole–De Raedt replacement that does not reduce to the old bead factor for a constant potential, or to the trapezoid rule for a linear one (Monte Carlo over 4000 sampled Brownian bridges); and Jensen's inequality failing for the Coulomb slice on those bridges.

Would not have caught: the size of the Monte Carlo error beyond the stated tolerance (5 × 10⁻⁴ on the linear case); the finiteness of the averaged potential at the nucleus (check 10, D12); anything in the slide text.

History: the first run stopped with an error before H3, because NumPy 2 removed `np.trapz`; it was renamed to `np.trapezoid` and the script re-run. H1 and H2 gave the same results in both runs. The recorded output is from the re-run.
