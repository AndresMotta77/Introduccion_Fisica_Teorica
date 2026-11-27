# assets/code — P003.S04

Every script that was run, paired with its verbatim output (`<script>.out`) and a coverage note (`<script>.coverage.md`). The coverage notes of the checks are copied verbatim from the answer of the same round: the text of the verification subsection up to its first code listing. Superseded, diagnostic and bookkeeping scripts carry a short note saying that they are not verifications. `slice_kernel.py` is the code under test, not a check. Where a script or an output was not kept, a `MISSING` file says so and points to where the record is.

`round-1/` holds the runs of 2026-11-13 (answer-1), including the failed first runs and the diffs between runs. `round-2/` holds the re-runs of 2026-11-25 (answer-2), with the diffs of the six scripts changed since round 1. `round-3/` holds the re-runs of 2026-11-26 (answer-3) into an emptied output directory, the two runs of `compare_r3.py`, the round-3 lint and its two outputs, the bookkeeping files of the run (`checks_status.txt`, `*.exit`) and the line diff `diff_answer_2_3.txt` of answer-2 against answer-3. `spectrum.jsonl` and `spectrum_small.jsonl` in each round are the production data; rounds 2 and 3 reproduce round 1 bitwise (`compare_runs.out`, `compare_r3.out`). The `assembly/` subfolders contain the fragments and the script that assembled each answer. `log/` holds the scripts /log ran.

The scripts refer to each other and to their outputs by relative paths of the solver's working directories (`code/`, `out/`, and for rounds 2 and 3 the parent round's folders). To re-run them, restore that layout: a round's scripts in `code/`, its outputs in `out/`.

Original output filenames:

| round | `.out` file | original name |
|---|---|---|
| round-1 | check_a.out | check_a.out |
| round-1 | check_a_run1.out | check_a_run1_FAILED.out |
| round-1 | slice_kernel.out | (none) |
| round-1 | slice_kernel_before_quadfix.out | (none) |
| round-1 | check_b.out | check_b.out |
| round-1 | check_b_run1.out | check_b_run1_PARTFAIL.out |
| round-1 | check_c_kernel.out | check_c_kernel.out (run 3) |
| round-1 | check_c_kernel_run1.out | check_c_kernel_run1_FAILED.out |
| round-1 | check_c_kernel_run2.out | check_c_kernel_run2.out |
| round-1 | diag_c.out | diag_c.out |
| round-1 | hydrogen_exact.out | hydrogen_exact.out |
| round-1 | check_c_controls.out | check_c_controls.out |
| round-1 | run_spectrum.out | run_spectrum.log |
| round-1 | run_spectrum_small.out | run_spectrum_small.log |
| round-1 | timing.out | timing.out |
| round-1 | analyze.out | analyze_9tau.out |
| round-1 | analyze_run1.out | analyze_9tau_run1_roundedtau_BUG.out |
| round-1 | analyze_small.out | analyze_small.out |
| round-1 | analyze_extrap.out | analyze_extrap.out |
| round-1 | make_tables.out | make_tables.out |
| round-2 | check_a.out | check_a.out |
| round-2 | slice_kernel.out | (none) |
| round-2 | check_b.out | check_b.out |
| round-2 | diag_b6iii.out | diag_b6iii.out |
| round-2 | ast_compare.out | ast_compare.out |
| round-2 | check_c_kernel.out | check_c_kernel.out |
| round-2 | hydrogen_exact.out | hydrogen_exact.out |
| round-2 | check_c_controls.out | check_c_controls.out |
| round-2 | run_spectrum.out | run_spectrum.log |
| round-2 | run_spectrum_small.out | run_spectrum_small.log |
| round-2 | compare_runs.out | compare_runs.out |
| round-2 | analyze.out | analyze_9tau.out |
| round-2 | analyze_small.out | analyze_small.out |
| round-2 | analyze_extrap.out | analyze_extrap.out |
| round-2 | make_tables.out | make_tables.out |
| round-2 | lint_doc.out | (none) |
| round-3 | check_a.out | check_a.out |
| round-3 | slice_kernel.out | (none) |
| round-3 | check_b.out | check_b.out |
| round-3 | diag_b6iii.out | diag_b6iii.out |
| round-3 | ast_compare.out | ast_compare.out |
| round-3 | check_c_kernel.out | check_c_kernel.out |
| round-3 | hydrogen_exact.out | hydrogen_exact.out |
| round-3 | check_c_controls.out | check_c_controls.out |
| round-3 | run_spectrum.out | run_spectrum.log |
| round-3 | run_spectrum_small.out | run_spectrum_small.log |
| round-3 | compare_runs.out | compare_runs.out |
| round-3 | analyze.out | analyze_9tau.out |
| round-3 | analyze_small.out | analyze_small.out |
| round-3 | analyze_extrap.out | analyze_extrap.out |
| round-3 | make_tables.out | make_tables.out |
| round-3 | compare_r3.out | compare_r3.out (run 2) |
| round-3 | compare_r3_run1.out | compare_r3_run1.out (script kept as compare_r3_run1.py.txt) |
| round-3 | lint_doc.answer2.out | lint_answer2.out (positive control on answer-2) |
| round-3 | lint_doc.answer3.out | lint_answer3.out (on answer-3) |

Execution environment: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy and mpmath as printed in the scripts' headers, pandoc and pdfTeX as in `log/latexmk.out`. Audit 1 executed independent code of its own (not included here; described in `audits/audit-report-1.md`, pass 6b). Audit 2 did not re-execute the production runs or `check_b.py`.
