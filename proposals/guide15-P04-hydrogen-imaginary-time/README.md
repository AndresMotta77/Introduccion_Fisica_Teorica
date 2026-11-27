# Guide 15, Project 04 — The hydrogen ground state from imaginary-time path integrals

Research proposal and introduction to Project 04 of the course's path-integral
project guide (*Guía 15: proyectos integrales de camino*): computing the hydrogen
ground-state energy from an imaginary-time path integral, with the Coulomb
singularity treated in a controlled way.

Written by Claude in the role of principal investigator, at the user's request,
for doctoral candidates or group members taking the problem on, and as a
presentation for collaborators or funding. First version 2026-10-04; rewritten
2026-10-05 after the user's review; the presentation was rebuilt in Beamer the same
day after a second review of the slides, and then rebuilt again in the earlier Slides
style with LaTeX-rendered equations after a third (see below).

**This is not a solve-loop problem.** It has no prompt0, no answer-k, no audit, and
no row in `index.yaml`. If Project 04 is later run through the loop as `P00n`, this
proposal (Sections 3–5 and the preliminary calculations above all) is prior
knowledge for any solver that is given it or retrieves it, and should be declared
in that problem's `sources/independence.md` and `meta.yaml`.

## Contents

| Path | What it is |
|---|---|
| `tex/proposal.tex`, `tex/proposal.pdf` | The proposal, 28 pages. Builds with `latexmk -pdf proposal.tex` from `tex/` (needs `lmodern`, TikZ not required: Figure 2 is included as a PDF). |
| `figures/` | Figures for the proposal (PDF and PNG). `figures/tikz/` holds the TikZ source of the time-slicing diagram; `figures/slides/` holds the figures of the second Slides version; `figures/beamer/` holds the figures of the Beamer deck, with the TikZ source of the chain diagram in `figures/beamer/src/`; `figures/slides-v3/` holds the PNG figures of the current Slides deck. |
| `code/check*.py` | Fourteen checks plus one addendum, each with its `.out` and (except the addendum) a `.coverage.md` saying what it can and cannot detect. Checks 1–8 support the proposal; checks 9–14 cover the formulas and derivation steps that appear only in the decks. |
| `code/figures*.py` | Rebuild the figures (from the saved `.npz` outputs where there are any). `figures_beamer.py` makes the Beamer figures, `figures_slides_v3.py` the figures of the current Slides deck. |
| `deck/source/`, `deck/build/`, `deck/equations/` | The presentation, a Claude Slides artifact with 33 slides: its files as published, the script that writes them, and the LaTeX source of every equation with the script that renders them to PNG. |
| `deck/beamer/` | The same material as a LaTeX Beamer deck, `slides.tex` and `slides.pdf`, 29 slides. |
| `deck-short/` | A seven-slide, five-minute version for students outside the project (Claude Slides artifact), with its source and build files. |
| `original/project-04-es.md` | The Spanish statement of Project 04 from the guide, with a translation. |

## Structure of the proposal

1. Introduction
2. The hydrogen atom in the standard textbooks (Zettili §6.3.5, Shankar ch. 13,
   Sakurai and Napolitano §3.7), with the radial solution worked out, and what the
   same books say about path integrals
3. The path-integral description of the same atom: imaginary time, how the path
   integral is divided (in time, then within each slice), two ways to sample it,
   and a side-by-side comparison with the textbook model
4. Where the two descriptions part: the primitive weight is not integrable at the
   nucleus; the exact (Feynman–Kac) propagator is finite
5. The work of Kole and De Raedt (2001): setting, diagnosis, construction, the
   oscillator test (reproduced), the Coulomb case, results, assessment
6. Other approaches (pair density matrix, guided DMC, Duru–Kleinert, truncation)
7. Estimators and the measure
8. Current work
9. Preliminary calculations
10–14. Research questions, plan, risks, use of AI, expected results

## The deck

The presentation is a Claude Slides artifact,
<https://claude.ai/artifact/LiUh3cMDppoRXoBhJuGsKh> (version 7, 33 slides), in the
cream-and-navy style of its first versions. Every display equation is typeset by
LaTeX and placed on the slide as a PNG. The artifact is private until shared from its
Share menu, and it exports to `.pptx` or PDF from there.

- `deck/equations/equations.py` holds the LaTeX of every equation in the two Slides decks
  (98; the `short-*` entries are for the five-minute deck);
  `render_equations.py` renders each with pdflatex (Latin Modern, 12 pt, colour
  #14213D) and rasterises it at twice its display size; `png/sizes.json` records the
  display sizes. The PNGs themselves are not committed: rerun the script.
- `deck/build/build.py` (with `content.py`) writes `deck/source/deck.json` and one
  `deck/source/slides/<id>.html` per slide. `assets.json` maps each PNG to the asset
  id it received when uploaded to the artifact, so `deck/source` is exactly what was
  published. `python3 build.py preview` writes `deck/build/preview.html` for a look in
  a browser after the PNGs have been rendered.
- The figures are `figures/slides-v3/*.png`, from `code/figures_slides_v3.py` and the
  TikZ chain diagram.

The Beamer version, `deck/beamer/slides.pdf` (29 slides), has the same content with
denser slides. It builds with `latexmk -pdf slides.tex` from `deck/beamer/`.

A five-minute version for students outside the project, seven slides, is a separate
artifact, <https://claude.ai/artifact/Un6fG62ThERyH35xQZk9yh>; see `deck-short/README.md`.

## Revision of 2026-10-05

The user found the first version unsatisfactory and asked for four changes: start
with a comparison with the hydrogen atom of the standard textbooks; explain more
clearly how the path-integral model is divided; discuss the Kole–De Raedt paper in
detail; and write more naturally throughout, without AI-style phrasing. The
document and the deck were rewritten accordingly. New material: Section 2
(textbooks), Section 3.2 and Figure 2 (division of the path integral), Section 5
(Kole–De Raedt, with Figure 4), check 7 (reproduction of their Table I) and check 8
(symbolic checks of the textbook solution and the slicing identities).

## Revision of the slides, 2026-10-05

The user asked for changes to the slides only: improve the classical solution of the
hydrogen atom, stating methods and results; give the divergence at r = 0 context;
remove the slide on what the textbooks say about path integrals; introduce the
propagator and the path integral properly; replace the two pilot-calculation slides
by an introduction to quantum Monte Carlo for path integrals; make the goals
realistic for students who take other courses; remove the risks slide; rewrite the
summary accordingly; and typeset every equation with LaTeX. The user chose
a Beamer PDF.

What changed, slide by slide, in the Beamer deck:

- Slides 3–5: the textbook solution in full (separation, the radial equation and why
  u(0) = 0, the asymptotic forms, the substitution u = f v with its derivatives, the
  series recursion, why the series must stop, the spectrum), the results (spectrum,
  eigenfunctions, expectation values, comparison with experiment), and the other
  routes (Runge–Lenz, numerical, Duru–Kleinert).
- Slides 6–7: the point r = 0, from integrability and the cusp to the
  uncertainty-principle estimate and the rigorous bound H ≥ −2 hartree from Hardy's
  inequality, ending with why the protection is lost in the sliced path integral.
- Slides 8–12: the propagator (definition, composition, spectral form, free kernel),
  the short-time step and its error, Feynman's path integral, imaginary time with
  the Wick rotation written out, and what the imaginary-time propagator gives
  (ground-state projection, the divergent partition function, the open-path energy
  formula).
- Slides 13–14: how the path integral is divided, with a new chain diagram, and the
  discretised integral.
- Slides 15–17: quantum Monte Carlo for path integrals (why sampling, what is
  measured, path-integral Metropolis, diffusion Monte Carlo). These sit after the
  division of the path integral rather than at the old positions 16–17, because they
  need the discretised action.
- Slides 18–24: comparison table, the divergence, the finite exact propagator, and
  Kole and De Raedt in four slides (method, oscillator test, Coulomb slice with the
  averaged potential, results and open points).
- Slide 25: other approaches (unchanged).
- Slides 26–27: goals for a semester at about four hours per student per week
  (four required goals, two optional) and the work plan in team-hours. They replace
  the research questions and the old plan.
- Slide 28: resources and expected results, adjusted to match those goals.
- Slide 29: the summary, rewritten to end on the semester goals.
- Removed: the slide on what the textbooks say about path integrals, the two pilot
  slides, and the risks slide.

The user then found the Beamer deck unattractive and asked to go back to the earlier
style with the equations rendered by LaTeX and inserted as images. The Slides artifact
was rebuilt with the same content as the Beamer deck, in the earlier look, as 33
slides: the derivations that shared a Beamer slide were spread over more slides
(the textbook solution over five, the point r = 0 over four), and the explanations
that crowded the Beamer slides moved into the speaker notes. The Beamer deck is kept
as a printable alternative.

## Provenance

- Author: Claude, configured model id `claude-opus-5-5`. The serving model and the
  effort level cannot be observed from inside the session: `unknown`.
- Conventions: `templates/CONVENTIONS.md` v1.5, read from this clone. Every
  bibliography item says whether it was retrieved and what was read (`ver: tool`)
  or is from memory (`ver: no`). Textbook locators come from tables of contents
  read this session; descriptions of the content of Shankar §8.5 and Sakurai §2.6
  and §3.7 are from memory and marked so.
- Preliminary calculations ran in Claude's sandbox: Python 3.13.16, NumPy 2.5.3,
  SciPy 1.18.1, SymPy 1.14.0, mpmath 1.3.0, fixed seeds.
- Changes after a first run, all described in the coverage notes: `check4`
  (walker initialisation, before the recorded run), `check5` (a printed note
  replaced by an order test), `check6` (erfc rewritten before simplifying),
  `check8` (bridge-marginal comparison rewritten), `check10` (a symbolic
  substitution rewritten with positive symbols), `check11` (a finiteness test
  rewritten). `check3` was not edited; its
  prefactor was refined in the separate addendum `check3b`.
- Literature finding: the arXiv version of Kole and De Raedt (physics/0102015v1)
  cites Duru and Kleinert as Phys. Lett. B84, 30 (1979); the publisher's record
  gives 84, 185–188.

## Not done

- No independent audit. The identities in Sections 2–7 are checked symbolically
  (checks 6 and 8), but the proofs have not been read by a second model or a
  person. Running `templates/audit-prompt.md` on Sections 3–5, or having a team
  member re-derive Propositions 1 and 2 unaided, is the recommended first step.
- One open residual: the branching-tail prefactor for the Gaussian trial function
  drifts from 0.8 to 1.25 of the refined prediction (`check3b`). Left as part of RQ2.
- Both decks were rendered and checked slide by slide for overflow and legibility
  (the Slides deck with a local browser preview, since the artifact's own renderer
  may wrap text slightly differently). Their formulas and derivation steps are
  covered by checks 9, 10 and 11. The text of the slides has not been reviewed by anyone
  else.
