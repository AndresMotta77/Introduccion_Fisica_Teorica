# Coverage — check12_short_deck.py

Would have caught: a wrong normalisation or eigenvalue in the ground state quoted on the five-minute deck, written with a0 in Gaussian units; a wrong conversion of the ground-state energy to electronvolts (13.6057 eV from the CODATA Rydberg energy); a statement about imaginary-time decay that does not hold (the state approaches phi_0, and the energy estimate approaches E0 with the expected ln|c0|^2/tau offset: -0.4949 at tau = 200 for c0^2 = 0.36); a sign error in the bead factor e^{+dtau/r}.

Would not have caught: anything in the slide text; the simplified product written on the beads slide (its exact form, with half weights on the end beads, is checked in check10 D10); equations reused from the full deck, which checks 9-11 cover.

History: run once; the recorded output is from that run.
