# Five-minute deck — Hydrogen from path integrals

Seven slides for a five-minute talk to students who are not working on Project 04, made as a
Claude Slides artifact: <https://claude.ai/artifact/Un6fG62ThERyH35xQZk9yh> (2026-10-05). The
user then edited it by hand (cover title, section labels, footer, slide 3), and Claude revised it
on request (cover typos and subtitle, a definition of the hartree on slide 2, slides 4 to 7
rewritten as numbered derivations).
Private until shared from the artifact's Share menu; exports to `.pptx` or PDF from Share ›
Export.

Outline, with about 40 seconds per slide (the speaker notes hold a script for each):

1. Title
2. The hydrogen atom in the textbooks: the Hamiltonian, E(n) = −1/(2n²) hartree (with the
   hartree defined), the 1s state and its radial probability
3. Why the electron does not fall into the nucleus: the uncertainty estimate; the kinetic
   energy protects the atom
4. Another way to get E₀: imaginary time picks out the ground state; Feynman's sum over paths
   with positive weights; quantum Monte Carlo
5. From paths to beads and springs: the discretised kinetic term is a spring between
   neighbouring positions, the potential a factor on each position (the same product as
   Kole and De Raedt's eq. (3), which they write without the picture)
6. The bead factor blows up at the nucleus, in three steps (the bead factor e^(Δτ/r), springs
   that stay bounded, the divergent integral), the plateau figure, and a comparison with
   slide 3: in the atom the kinetic energy wins, in the chain the potential wins
7. The way out: Kole and De Raedt change only the bead factor, replacing ΔτV(r_k) by its
   average over the free paths between neighbouring beads (finite at the nucleus, a lower
   bound by Jensen's inequality), with the bridge figure; then the semester's three goals

Same style as the full deck in `../deck/`. `source/` holds the deck's files as currently
published, including the hand edits. `build/build.py` and `build/content.py` wrote the first
version only; rerunning them would undo the later edits. `build/assets.json` maps each PNG to
its asset id in this artifact. The equations are the `short-*` entries (and a few others) of
`../deck/equations/equations.py`, rendered by `../deck/equations/render_equations.py`; the
figures are in `../figures/slides-v3/`. The new equations are checked in
`../code/check12_short_deck.py`, `../code/check13_short_beads.py` and
`../code/check14_short_slides67.py`.
