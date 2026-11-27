# Response to deliverables audit 1

Written 2026-11-27 by Claude (`claude-opus-5-5`, effort `unknown`) as PI in the project session, in
answer to `corrector-prompt-deliverables-1.md` (Part A: `audit-report-deliverables-1.md`). Verdict
received: ACCEPT-WITH-FIXES, nine MINOR findings and two NITs. Ten are accepted in full. D1.8 is
accepted in parts (a)–(c); part (d) is corrected in the other direction, since the records show the
claim was too narrow, not too broad. The audit ran without code execution and with web access.

After the changes the article's body still ends on page 6 (references on page 7), the AI note is one
page and the code guide four. The copies in `deliverables/` were refreshed. Frozen items were left
alone, except that the S04 orders in Sec. 3 gained the qualifier D1.9 asked for; the frozen ratios
themselves are unchanged.

| id | response | what changed, and where |
|---|---|---|
| D1.1 | accepted | Article Sec. 4 now gives the measured errors from `claude-audit-1/a_slice_action.out` and `a3_threshold_scan.out`: below 1e-7 on typical pairs, below 6e-7 with a bead near the nucleus, at most 1.8e-6 just above the grading threshold. It explains the budget entry: the typical error divided by Δτ is below 3e-7 hartree at every time step tested (7.4e-8/0.5, 9.2e-8/(1/3), 1.8e-8/(1/8), 7.7e-10/(1/32)), so the 1e-6 hartree entry in Table 2 is conservative and is kept. The earlier sentence ("at most 3.2e-6 hartree at Δτ = 1/32") applied the largest typical error to the smallest step, which was the inconsistency. Table 3 row: result now "typical < 1e-7; 1.8e-6 at the grading threshold", so the pre-registered criterion |δI| < 1e-6 is visibly missed there. The same figures are in the code guide (Sec. 2.1 and limitations) and in the `slice_action.py` docstring. |
| D1.2 | accepted | Code guide Sec. 5: lists the keys `RunResult.save` writes and says the final paths stay in memory and are not saved. |
| D1.3 | accepted | AI note, Roles: S02–S04 in a clean context, S01 in a session attached to the project. |
| D1.4 | accepted | Reference [3] now reads ch. 21, sec. 21.2. Checked by fetching the second edition's table of contents: 21.2 is "Imaginary Time Formalism"; ch. 8 covers the real-time path integral only. |
| D1.5 | accepted | Article, AI paragraph: the Claude audit is described as combining scripts written and run by a separate agent with the author's review, each item marked by its source. AI note: "Two audits" (not "independent"), and C1.1 is attributed to the agent's simulation with the note that the report also holds the author's review; the table row reads "agent and author". README Provenance now names both results audits and this one; the code guide's last limitation says the same. |
| D1.6 | accepted | Article Sec. 5: "The mixed end-bead value at Δτ = 1/8 is 1.672(4)". |
| D1.7 | accepted | Article Sec. 5: the 84 comparisons are "energies, end-bead ⟨r⟩ and middle-bead moments", and a sentence names the other two points beyond \|z\| = 2 (middle-bead moments of the short primitive control at η = 0.3, sized for the energy, still drifting after the warm-up; Claude audit C1.4). |
| D1.8 | (a)–(c) accepted; (d) corrected the other way | (a) "17 suspected errors; 16 are assigned to the chunk that should settle them, and one was settled while the proposal was written." (b) "with the joint fit selected, as here, the error budget covers 90% instead of 68%". (c) QUESTION added to the severities. (d) The audit prompts in the repository (`S01/prompts/audit-prompt-1.md`, `S02/prompts/audit-prompt-01.md`, `S03/prompts/audit-prompt-1.md`, `S04/prompts/audit-prompt-1.md`) all carry the template's placeholder in `[FOCUS]`, so the block went out empty in S01–S04, S03 and S04 included. The note now says S01–S04. The auditor's further point, that "four files" in `paper/kole-deraedt-2001/` cannot be verified, is right in substance: the folder holds `chunks.md` (claim map and chunk ledger), `errata.md` and the `pi-checks/` scripts. The sentence no longer gives a number of files. |
| D1.9 | accepted | Sec. 3: "asymptotic orders 3/2 and 2 extrapolated from local slopes that reach 1.40 and 1.96–1.99 at the smallest steps (S04)". Sec. 6: "by extrapolation (S04; the local slope reaches 1.40 at Δτ = 2^-8)". Controls: "e^{Δτ/η} ≥ λ₀ ≥ C(Δτ) e^{Δτ/η} η³ for η small compared with √Δτ", with the origin of both bounds and C ∝ Δτ^{-3/2}, matching the auditor's derivation. |
| D1.10 | accepted | Table 3 is referenced at the start of Controls. Fig. 1 is cited in Sec. 2. The slice-potential figure now precedes the level-error figure, so Figs. 1–8 are first cited in order. |
| D1.11 | accepted | (1) stray comma removed; (2) E_eig used throughout the sentence; (3) Table 2 caption says the total is computed from unrounded entries; (4) `plotting.z_scores` now puts the note in the empty band below the flagged row, and `fig5_z_scores` was redrawn from the same data, with no other change; (5) the code-guide example uses `OBS_R_MID`; (6) parentheses added in `(4DΔτ)` and `(2DΔτ)`, and the code guide notes that its a(t) and s are m(u) and l in the article; (7) the code-guide test table lists the primitive and free actions, and the README now gives "an error in the definition of the action itself" for `test_slice_action.py`. |

Also changed, to keep the article within six pages after the additions: three figures are slightly
narrower, and the closing sentence of the AI paragraph is shorter. The detailed list of package tests
is left to the code guide.

No second round is planned unless the team asks for one. None of the findings was a BLOCKER or MAJOR.
