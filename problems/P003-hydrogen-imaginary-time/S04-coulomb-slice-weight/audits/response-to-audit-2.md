# Response to audit 2 — P003.S04

Verbatim §11 of `answers/answer-3.md` (round 3, 2026-11-26). Not reviewed by an auditor: answer-3 was not audited.

## 11. Response to audit 2

Audit 2 returned `ACCEPT` with one NIT, F2.1, made of three presentation items. I checked each item against `answer-2.md` before acting. All three are real, and F2.1 is accepted; no part of it is contested. I also scanned the whole of `answer-2.md` for further instances of the three defect types, with the extended lint of §4.10. It finds the three listed items and nothing else.

| id | severity | decision | what changed | where |
|---|---|---|---|---|
| F2.1 | NIT | accepted (all three items) | (1) Confirmed: the placeholder for `code/check_a.py` occurred twice in the §4.2 source, so the listing was printed before and after the note on R16. The second occurrence is removed. The order is now listing, note, output. (2) Confirmed: §4.1 item 1 still wrote $\mathcal N\lambda_0^3$; it now reads $\mathcal N\lambda_{\mathrm G}^3$. I checked that the sentence is true and not only renamed. $\mathcal N = (4\pi D\tau)^{-3/2}e^{-kD\tau^2/2}$ has units $L^{-3}$, and $\lambda_{\mathrm G} = \sqrt{\pi/(\alpha+\nu/2)}$ has units $L$ because $\alpha$ and $\nu$ are inverse squared lengths (§3.3.5). So $\mathcal N\lambda_{\mathrm G}^3$, the top eigenvalue in (C14), is dimensionless. The round-2 lint had printed this occurrence among three hits of the old symbol. I took all three for the intended history mentions (symbol table and §10) without checking each, which is how it survived (R19). (3) Confirmed: the citation before (B19) had a backslash before each of its two quotation marks. Both backslashes are removed. | §4.2; §4.1 item 1; §3.2.5, paragraph before (B19); §4.10; §7 R19 |

Localized edits inside frozen sections. No equation, statement, number or table changed:
- §3.2.5: the two backslashes (F2.1(3)).
- §4.2: the duplicate placeholder (F2.1(1)). §4.1 is not in the frozen list; its edit is F2.1(2).
- §4.2–§4.9: the required output asks for a re-run with the new output pasted, so the labels that name the round of each output now say round 3. The opening paragraph of §4 and the paragraphs of §4.7 and §4.8 now say what was re-run and what it was compared with. §4.9 is now the round-3 run log, and the round-2 log stays in `answer-2.md` §4.9. The descriptions of what changed in round 2 are kept, since they remain true of the code.
- §1: item 6 added (round-3 addendum). prompt0 §6 asks for a prior-knowledge declaration, and I have read a new audit since round 2. No existing item changed.
- §7: R16 now cites the round-3 output as well; R19 added. §8: audit report 2 added under Consulted. No physics source was added or removed.

Found in the final scan and not edited, because the section is frozen. §6, item (c), second bullet, says the measured effective orders "are clearly not the declared ones". prompt0 §6 asks the answer to avoid "clearly". Here the word qualifies a numerical comparison (1.0–1.3 and 1.74–1.90 against the declared 1.5 and 2), not an inference step, and nothing rests on it. The suggested replacement is "are not the declared ones". I raise it here rather than edit a frozen section.

Not frozen, also changed: the opening line and §0 (round number, date, audit-2 verdict, directories).

New in round 3, not requested by the audit:
- §4.10: `compare_r3.py`, which shows that every script is byte-identical to round 2 and every log identical apart from wall-clock timings. Its first run failed on a wall-clock column (B2, t[s]) that I had not normalised. Both runs and the change are reported there.
- §4.10: the extended `lint_doc.py`, with a positive control on `answer-2.md`.
- No script used in rounds 1–2 was edited. `compare_runs.py` was re-run as frozen; §4.7 explains that its printed label "round-2" refers to its input directory, which in this run holds the round-3 data.
