# Coverage — check2_radial_reference.py

Would have caught:
- A wrong s-wave spectrum from the reference solver (Richardson-extrapolated E_1s, E_2s, E_3s agree with -1/(2n^2) to < 4e-10), and a solver whose error is not O(h^2) (ratios printed, 3.995–4.000).
- Using the wrong radial measure: <r> computed with |R|^2 dr instead of r^2 |R|^2 dr gives 0.503, not 1.5, and is flagged.
- A virial-theorem violation (<V>/E = 2.000000).

Would not have caught:
- Any l > 0 state, finite nuclear mass, fine structure, or anything beyond the nonrelativistic point-nucleus model.
- Box effects for highly excited states beyond 3s; only L = 30 vs 60 is compared (3s shifts by 1.3e-4 at L = 30).
- Errors shared with the path-integral codes, because it shares nothing with them except the Hamiltonian; that independence is its purpose.

The exact values -1/(2 n^2) are printed for comparison only and are not used by the solver.
