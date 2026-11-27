# P003 — Presentation of S01 to S03, compared with Kole and De Raedt

A talk of about twelve minutes (thirteen slides, under the fifteen the user set) on the first
three subproblems: S01, why the primitive path integral of hydrogen is infinite; S02, the
Kole–De Raedt lower bound and the approximant built from it; S03, the paper's oscillator test.
Every result is set beside what the paper says. The user asked for it on 2026-11-13, after S02
and S03 closed. It was built by Claude (configured model `claude-opus-5-5`).

## The deck

A Claude Slides artifact: https://claude.ai/artifact/TQtWXTLCuvhTo33ToVemTc (version
`1794574050-90b0`, 2026-11-13, 13 slides at 16:9). Its sharing setting was `public` when the
last version was published; it can be downloaded from the page as `.pptx` or PDF. Every slide
carries its explanation in the speaker notes; `speaker-notes.md` has all of them.

`artifact/` is a copy of the deck's own files as published: `deck.json`, `deck.css` and one HTML
file per slide. Images there are addressed as `/_blob/<id>`, which resolves only inside the
artifact; `build/assets.json` maps each id to its image, and the images are in `equations/png/`,
`figures/` and, for slide 3, `../phase1/figure/fig_growth.png`.

| # | slide id | content | source |
|---|---|---|---|
| 1 | cover | title | — |
| 2 | roadmap | the paper's argument as four subproblems, with their status | each subproblem's `meta.yaml` |
| 3 | s01 | the primitive trace, the one-bead lower bound, the growth figure | S01 `final.md` (a), B.1; phase 1 figure |
| 4 | fix | Feynman–Kac, Jensen, the bound (∗) = paper (14) | S02 `final.md` eqs. (10), (18), (19); §3.4 |
| 5 | bridge | the bridge average, the approximant = paper (16), Ẑ_m ≤ Z, the trapezium identity | S02 eqs. (4)–(6), (21), (23), (24) |
| 6 | tight | the local defect and the 1/m² error; the oscillator figure | S02 eqs. (26), (30), (35), (51) |
| 7 | coulomb | the erf average, the bound q²√(πτ/D), K_τ(0,0); figure against S01's exact kernel | S02 eqs. (44)–(48); S01 check C4 |
| 8 | paper02 | S02 against the paper: (14) agrees; E2, E3, E4; finiteness; error order | `../../paper/kole-deraedt-2001/errata.md`, claim map in `chunks.md` |
| 9 | osc | w, Ẑ_m, Z_m for the oscillator; E5, E6 | S03 eqs. (9), (18), (19); errata E5, E6 |
| 10 | table1 | Table I against S03; E7 | S03 table in §3.2; `figures/table1_compare.out`; errata E7 |
| 11 | levels | λ_n, E_n(τ) for both slicings; figure | S03 eqs. (23), (24), (27), (28) |
| 12 | checks | solver, auditor, our own checks, what was not done | `audits/` and `sources/independence.md` of S02 and S03; pi-checks pc1, pc3, pc4 |
| 13 | summary | four results and the next step (S04) | — |

## Numbers quoted on the slides

| slide | value | where it comes from |
|---|---|---|
| 3 | K₁(0,0) = 0.91957 | S01 check C4, route (i): 0.9195694112; recomputed in `figures/figures.out` |
| 3 | 33 orders of magnitude by Δτ/100 | `../phase1/figure/figure.out`: log₁₀ I = 0.782 at a/η = 15, 33.547 at a/η = 100 |
| 7 | 0.920 against 0.779 at τ = 1 | `figures/figures.out`: exact K = 0.919569, bound (2πτ)^(−3/2) e^√(2πτ) = 0.778655 |
| 9 | (19) as printed gives 4.84 at β = 1, m = 100 | errata E6, from pi-checks pc1 route A |
| 10 | 22 agree, 4 differ in the last digit, 4 do not reproduce | `figures/table1_compare.out` |
| 10 | the six table rows | printed values: pc1's transcription of Table I; S03 values: S03 `final.md` §3.2, rounded to 5 decimals |
| 10 | exact 1.08198, 0.50678, 0.50005 | ½ coth(β/2) for β = 1, 5, 10 |
| 11 | τ > √6 | S03 eq. (26) and §2.3; pi-checks pc3 |
| 12 | verdicts and audit conditions | S02 and S03 `audits/audit-report-1.md` run headers (code execution: no) and `findings.yaml` |

## Figures

`figures/figures.py` computes four figures from closed forms that S01–S03 derived and their
audits accepted; its printed values are in `figures/figures.out`. The bridge samples use a fixed
seed. Units: D = ½ and κ = 1 for the S02 figures, atomic units (q = 1) for the Coulomb one,
ħ = M = ω = 1 for S03.

- `fig_bridge.png` (slide 5): sampled free bridges with m(u) ± σᵤ, S02 eqs. (5)–(6).
- `fig_osc.png` (slide 6): ln K − ln R for the oscillator at x = x′ = 1, from S02 eqs. (12) and
  (50), at 30 digits, against the small-τ law (30) and the large-τ growth of (51).
- `fig_coulomb.png` (slide 7): S01's exact K_τ(0,0) (bound-state sum plus continuum, the formula
  of S01 check C4) against S02's bound (47), both over the free kernel. It reproduces
  K₁(0,0) = 0.9195694112.
- `fig_levels.png` (slide 11): E_n(τ) for n = 0, 1, 2 from S03 eqs. (23)–(24).

These figures were computed for the deck after S02 and S03 closed. No auditor has read them.
The comparison on slide 7 combines two subproblems' results; neither subproblem made it.

## Equations

Every equation is typeset by LaTeX and placed as an image. `equations/equations.py` holds the
LaTeX of all 22 (two of them, `s1_res` and `s3_modes`, were rendered but not used);
`equations/render.py` is the phase 1 renderer, unchanged, and writes `equations/png/` at 480 dpi,
shown at half size. `equations/sizes.json` has each image's pixel and display size.

## Rebuilding

`build/build.py <root>` writes `project/deck.json`, `project/deck.css` and the slides under
`<root>` from the content held in the script, the image ids in `build/assets.json` and the sizes
in `equations/sizes.json`. It stamps `createdOnFiles.at` with the current time; the published
value is in `artifact/deck.json`. `build/preview.py <root>` renders local copies of the slides in
headless Chrome, with the images inlined, and reports each slide's lowest content edge against the
920 px footer line. Run before publishing, with fallback fonts (Georgia and Arial, slightly wider
than the deck's faces), every slide fitted.

## Where the deck simplifies or departs from the records

- Slide 8 and the summary call E2–E4 and E5–E6 misprints. In `errata.md` they are still
  `candidate`: S02 and S03 derived the corrected forms independently, but no open-book round put
  the paper in front of a solver, and the ledger's statuses have not been updated.
- Slide 10 counts the paper's approximant values only (30), not its exact-energy column, which
  agrees throughout.
- Slide 12 describes the S02 and S03 solvers. S01's solver ran inside the Vibe Physics project
  and its prompt did not bar the paper (S01 README §3).
- The errata were read against arXiv:physics/0102015v1. The published version, Phys. Rev. E 64,
  016704 (2001), has not been read; the deck says so on slides 8 and 12.

## Open items

- The cover still reads "[Team names]".
- The S02 and S03 audits ran without the `[FOCUS]` blocks prepared in `chunks.md`, so the
  decisive tests and the perturbation test did not run. Slide 12 says so.
- The `errata.md` statuses for E2–E7 could be moved to `confirmed` once someone decides that an
  audited closed-book derivation is enough to settle them.
