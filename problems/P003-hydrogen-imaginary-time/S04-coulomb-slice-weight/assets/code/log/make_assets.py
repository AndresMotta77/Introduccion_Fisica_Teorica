# make_assets.py -- assemble assets/code/ for P003.S04 from the solver's working folders
# (/home/claude/p003 = round 1, .../r2 = round 2, .../r3 = round 3).
# Scripts are copied byte for byte. Each output is copied to <script>.out (or
# <script>.<variant>.out); original filenames are listed in the folder README.
# Coverage notes of the checks are copied verbatim from the answer of the same round:
# the text of its verification subsection up to the first code listing, which holds
# "what it tests / would have caught / would not catch". Superseded, diagnostic and
# bookkeeping scripts carry a short note saying that they are not verifications.
import pathlib, shutil, re
P = pathlib.Path('/home/claude/p003'); R2 = P / 'r2'; R3 = P / 'r3'
A = pathlib.Path('/home/claude/log/S04/assets/code')
ANS = {'round-1': (P / 'answer-1.md').read_text(encoding='utf-8'),
       'round-2': (R2 / 'answer-2.md').read_text(encoding='utf-8'),
       'round-3': (R3 / 'answer-3.md').read_text(encoding='utf-8')}
ANSNAME = {'round-1': 'answer-1', 'round-2': 'answer-2', 'round-3': 'answer-3 (= final.md)'}

def section(rnd, head, stop=None):
    t = ANS[rnd]
    i = t.index(head)
    j = t.index(stop, i) if stop else t.index("\n`code/", i)
    return t[i:j].rstrip() + "\n"

def cov(rnd, head, stop=None, extra=""):
    return (f"Coverage note, copied verbatim from {ANSNAME[rnd]} §{head.split(' ')[1]} "
            f"(the text before the first code listing of that subsection).{extra}\n\n" + section(rnd, head, stop))

rows = {'round-1': [], 'round-2': [], 'round-3': []}

def put(rnd, script, out=None, variant=None, note=None, missing_script=None, origname=None):
    d = A / rnd; d.mkdir(parents=True, exist_ok=True)
    stem = pathlib.Path(script).stem if not isinstance(script, str) or script.endswith('.py') else script
    stem = pathlib.Path(str(script)).stem
    name = stem + (f".{variant}" if variant else "")
    if missing_script:
        (d / f"{name}.py.MISSING.md").write_text(missing_script.strip() + "\n", encoding='utf-8')
    elif script is not None and pathlib.Path(script).exists():
        if pathlib.Path(script).resolve() != (d / pathlib.Path(script).name).resolve():
            shutil.copyfile(script, d / pathlib.Path(script).name)
    if out:
        shutil.copyfile(out, d / f"{name}.out")
    if note:
        (d / f"{name}.coverage.md").write_text(note.strip() + "\n", encoding='utf-8')
    rows[rnd].append((name, origname or (pathlib.Path(out).name if out else '(none)')))

def copyraw(rnd, src, dst=None):
    d = A / rnd; d.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, d / (dst or pathlib.Path(src).name))

UNDER_TEST = ("`slice_kernel.py` is the code under test, not a check: it implements (B7), (B13), (B16) "
              "and the radial kernel (C6), and `build_matrices` for (c). It is tested by `check_b.py`, "
              "`check_c_kernel.py` and `check_c_controls.py`; see their coverage notes.")
SUP = "Superseded version, kept as a record of a run; not a verification. {where} says what failed and what changed."
DIAG = "Diagnostic used to locate the cause of a failed check; not a verification. See {where}."
BOOK = "Bookkeeping script; not a verification of any physics claim. See {where}."

# ---------------- round 1 (2026-11-13), answer-1 ----------------
r = 'round-1'; C = P / 'code'; O = P / 'out'
put(r, C/'check_a.py', O/'check_a.out', note=cov(r, "### 4.2 Checks of part (a)"))
put(r, C/'check_a_run1.py', O/'check_a_run1_FAILED.out', note=SUP.format(where="answer-1 §4.2 (A2)"))
copyraw(r, O/'diff_check_a.txt')
put(r, C/'slice_kernel.py', None, note=UNDER_TEST + " This is the round-1 version as executed by runs 3 of `check_c_kernel.py` and the production runs.")
put(r, C/'slice_kernel_before_quadfix.py', None, note=SUP.format(where="answer-1 §4.3 (B5, run 1)") + " Code under test as it was for run 1 of `check_b.py`.")
copyraw(r, O/'diff_slice_kernel_quadfix.txt')
put(r, C/'check_b.py', O/'check_b.out', note=cov(r, "### 4.3 Checks of part (b)"))
put(r, C/'check_b_run1.py', O/'check_b_run1_PARTFAIL.out', note=SUP.format(where="answer-1 §4.3 (B5, B6)"))
copyraw(r, O/'diff_check_b.txt')
put(r, C/'check_c_kernel.py', O/'check_c_kernel.out', note=cov(r, "### 4.4 Checks of the partial-wave reduction (c)") , origname='check_c_kernel.out (run 3)')
put(r, C/'check_c_kernel_run1.py', O/'check_c_kernel_run1_FAILED.out', note=SUP.format(where="answer-1 §4.4 (C1)"))
put(r, 'check_c_kernel_run2', O/'check_c_kernel_run2.out',
    missing_script="MISSING — no separate copy. Run 2 executed the listed round-1 `check_c_kernel.py` with the version of `slice_kernel.py` from before the far-field branch of `radial_kernels` was added (answer-1 §4.4, last paragraph before the code). That intermediate `slice_kernel.py` was not kept as a file; `slice_kernel_before_quadfix.py` is an earlier state.",
    note=SUP.format(where="answer-1 §4.4"))
copyraw(r, O/'diff_check_c_kernel.txt')
put(r, C/'diag_c.py', O/'diag_c.out', note=DIAG.format(where="answer-1 §4.4 (C1, run 1)"))
put(r, C/'hydrogen_exact.py', O/'hydrogen_exact.out', note=cov(r, "### 4.5 Exact hydrogen functions"))
put(r, C/'check_c_controls.py', O/'check_c_controls.out', note=cov(r, "### 4.6 Control for (c)"))
put(r, C/'run_spectrum.py', O/'run_spectrum.log', note=cov(r, "### 4.7 Production runs for (c)"), origname='run_spectrum.log')
put(r, C/'run_spectrum_small.py', O/'run_spectrum_small.log', note=cov(r, "### 4.7 Production runs for (c)"), origname='run_spectrum_small.log')
copyraw(r, O/'spectrum.jsonl'); copyraw(r, O/'spectrum_small.jsonl')
put(r, C/'timing.py', O/'timing.out', note=BOOK.format(where="answer-1 §4.7 (cost of one kernel evaluation)"))
put(r, C/'analyze.py', O/'analyze_9tau.out', note=cov(r, "### 4.8 Analysis scripts"), origname='analyze_9tau.out')
put(r, 'analyze_run1', O/'analyze_9tau_run1_roundedtau_BUG.out',
    missing_script="MISSING — edited in place and not kept. Run 1 of `analyze.py` divided ln(lambda) by the dictionary key tau rounded to 12 decimals instead of the exact tau (answer-1 §4.8); the listed `analyze.py` carries the fix. The changed output lines are in `diff_analyze_bugfix_output.txt`.",
    note=SUP.format(where="answer-1 §4.8"), origname='analyze_9tau_run1_roundedtau_BUG.out')
copyraw(r, O/'diff_analyze_bugfix_output.txt')
for s in ('analyze_small', 'analyze_extrap', 'make_tables'):
    put(r, C/f'{s}.py', O/f'{s}.out', note=cov(r, "### 4.8 Analysis scripts"))
(A/r/'analyze_extrap.earlier-run.MISSING.md').write_text(
    "MISSING — an earlier run of `analyze_extrap.py`, before the drift lines of its section (4) were added, was printed to the session and not saved. answer-1 §4.8 states that it printed numbers identical to those of the listed run.\n", encoding='utf-8')
asm = A/r/'assembly'; asm.mkdir(exist_ok=True)
for f in sorted((P/'doc').iterdir()): shutil.copyfile(f, asm/f.name)
shutil.copyfile(P/'assemble.py', asm/'assemble.py')

# ---------------- round 2 (2026-11-25), answer-2 ----------------
r = 'round-2'; C = R2 / 'code'; O = R2 / 'out'
put(r, C/'check_a.py', O/'check_a.out', note=cov(r, "### 4.2 Checks of part (a)"))
put(r, C/'slice_kernel.py', None, note=UNDER_TEST + " Round-2 version: only the `radial_kernels` docstring differs from round 1 (`ast_compare.py`).")
copyraw(r, O/'diff_slice_kernel_r2.txt')
put(r, C/'check_b.py', O/'check_b.out', note=cov(r, "### 4.3 Checks of part (b)", "\n`code/slice_kernel.py`"))
copyraw(r, O/'diff_check_b_r2.txt')
put(r, C/'diag_b6iii.py', O/'diag_b6iii.out', note=DIAG.format(where="answer-2 §4.3 (B6(iii)) and R18"))
put(r, C/'ast_compare.py', O/'ast_compare.out', note=BOOK.format(where="answer-2 §4.3 (it shows that only a docstring of `slice_kernel.py` changed since round 1)"))
put(r, C/'check_c_kernel.py', O/'check_c_kernel.out', note=cov(r, "### 4.4 Checks of the partial-wave reduction (c)"))
copyraw(r, O/'diff_check_c_kernel_r2.txt')
put(r, C/'hydrogen_exact.py', O/'hydrogen_exact.out', note=cov(r, "### 4.5 Exact hydrogen functions"))
put(r, C/'check_c_controls.py', O/'check_c_controls.out', note=cov(r, "### 4.6 Control for (c)"))
for s in ('run_spectrum', 'run_spectrum_small'):
    put(r, C/f'{s}.py', O/f'{s}.log', note=cov(r, "### 4.7 Production runs for (c)"), origname=f'{s}.log')
copyraw(r, O/'spectrum.jsonl'); copyraw(r, O/'spectrum_small.jsonl')
put(r, C/'compare_runs.py', O/'compare_runs.out', note=cov(r, "### 4.7 Production runs for (c)"))
put(r, C/'analyze.py', O/'analyze_9tau.out', note=cov(r, "### 4.8 Analysis scripts"), origname='analyze_9tau.out')
for s in ('analyze_small', 'analyze_extrap', 'make_tables'):
    put(r, C/f'{s}.py', O/f'{s}.out', note=cov(r, "### 4.8 Analysis scripts"))
for f in ('diff_analyze_r2.txt', 'diff_analyze_small_r2.txt', 'diff_make_tables_r2.txt'):
    copyraw(r, O/f)
asm = A/r/'assembly'; asm.mkdir(exist_ok=True)
for f in sorted((R2/'doc').iterdir()): shutil.copyfile(f, asm/f.name)
shutil.copyfile(R2/'assemble.py', asm/'assemble.py')
put(r, R2/'lint_doc.py', None, note="Presentation lint of round 2, run on the assembled answer-2 during assembly; its output was printed to the session and not saved. Not a verification of any physics claim. answer-3 §4.10 and R19 explain what it missed: it printed the retired-symbol hits, and they were read by eye.")
(A/r/'lint_doc.out.MISSING.md').write_text(
    "MISSING — the round-2 lint output was printed to the session and not saved to a file. The round-3 lint (`round-3/lint_doc.py`) was run on answer-2 as a positive control; its output is `round-3/lint_doc.answer2.out`.\n", encoding='utf-8')

# ---------------- round 3 (2026-11-26), answer-3 ----------------
r = 'round-3'; C = R3 / 'code'; O = R3 / 'out'
put(r, C/'check_a.py', O/'check_a.out', note=cov(r, "### 4.2 Checks of part (a)"))
put(r, C/'slice_kernel.py', None, note=UNDER_TEST + " Byte-identical to round 2 (`compare_r3.py`).")
copyraw(r, O/'diff_slice_kernel_r2.txt')
put(r, C/'check_b.py', O/'check_b.out', note=cov(r, "### 4.3 Checks of part (b)", "\n`code/slice_kernel.py`"))
copyraw(r, O/'diff_check_b_r2.txt')
put(r, C/'diag_b6iii.py', O/'diag_b6iii.out', note=DIAG.format(where="final.md §4.3 (B6(iii)) and R18"))
put(r, C/'ast_compare.py', O/'ast_compare.out', note=BOOK.format(where="final.md §4.3; it compares the round-1 and round-2 trees by absolute path"))
put(r, C/'check_c_kernel.py', O/'check_c_kernel.out', note=cov(r, "### 4.4 Checks of the partial-wave reduction (c)"))
copyraw(r, O/'diff_check_c_kernel_r2.txt')
put(r, C/'hydrogen_exact.py', O/'hydrogen_exact.out', note=cov(r, "### 4.5 Exact hydrogen functions"))
put(r, C/'check_c_controls.py', O/'check_c_controls.out', note=cov(r, "### 4.6 Control for (c)"))
for s in ('run_spectrum', 'run_spectrum_small'):
    put(r, C/f'{s}.py', O/f'{s}.log', note=cov(r, "### 4.7 Production runs for (c)"), origname=f'{s}.log')
copyraw(r, O/'spectrum.jsonl'); copyraw(r, O/'spectrum_small.jsonl')
put(r, C/'compare_runs.py', O/'compare_runs.out', note=cov(r, "### 4.7 Production runs for (c)"))
put(r, C/'analyze.py', O/'analyze_9tau.out', note=cov(r, "### 4.8 Analysis scripts"), origname='analyze_9tau.out')
for s in ('analyze_small', 'analyze_extrap', 'make_tables'):
    put(r, C/f'{s}.py', O/f'{s}.out', note=cov(r, "### 4.8 Analysis scripts"))
for f in ('diff_analyze_r2.txt', 'diff_analyze_small_r2.txt', 'diff_make_tables_r2.txt'):
    copyraw(r, O/f)
cov10a = cov(r, "### 4.10 Round-3 checks", "\n`out/compare_r3_run1.out`:")
put(r, C/'compare_r3.py', O/'compare_r3.out', note=cov10a, origname='compare_r3.out (run 2)')
shutil.copyfile(O/'compare_r3_run1.py.txt', A/r/'compare_r3_run1.py')
put(r, A/r/'compare_r3_run1.py', O/'compare_r3_run1.out', note=SUP.format(where="final.md §4.10"), origname='compare_r3_run1.out (script kept as compare_r3_run1.py.txt)')
copyraw(r, O/'diff_compare_r3_run1_run2.txt')
t3 = ANS[r]; i = t3.index("`lint_doc.py` [N] is the presentation check"); j = t3.index("\n`lint_doc.py`:", i)
covlint = "Coverage note, copied verbatim from answer-3 §4.10 (the paragraph on `lint_doc.py`).\n\n" + t3[i:j].rstrip() + "\n"
shutil.copyfile(R3/'lint_doc.py', A/r/'lint_doc.py')
shutil.copyfile(O/'lint_answer2.out', A/r/'lint_doc.answer2.out')
shutil.copyfile(O/'lint_answer3.out', A/r/'lint_doc.answer3.out')
(A/r/'lint_doc.coverage.md').write_text(covlint, encoding='utf-8')
rows[r].append(('lint_doc.answer2', 'lint_answer2.out (positive control on answer-2)'))
rows[r].append(('lint_doc.answer3', 'lint_answer3.out (on answer-3)'))
for f in ('checks_status.txt', 'run_spectrum.exit', 'run_spectrum_small.exit', 'diff_answer_2_3.txt'):
    copyraw(r, O/f)
asm = A/r/'assembly'; asm.mkdir(exist_ok=True)
for f in sorted((R3/'doc').iterdir()): shutil.copyfile(f, asm/f.name)
shutil.copyfile(R3/'assemble.py', asm/'assemble.py')

# ---------------- README ----------------
tab = ["| round | `.out` file | original name |", "|---|---|---|"]
for rnd in rows:
    for stem, orig in rows[rnd]:
        tab.append(f"| {rnd} | {stem}.out | {orig} |")
readme = """# assets/code — P003.S04

Every script that was run, paired with its verbatim output (`<script>.out`) and a coverage note (`<script>.coverage.md`). The coverage notes of the checks are copied verbatim from the answer of the same round: the text of the verification subsection up to its first code listing. Superseded, diagnostic and bookkeeping scripts carry a short note saying that they are not verifications. `slice_kernel.py` is the code under test, not a check. Where a script or an output was not kept, a `MISSING` file says so and points to where the record is.

`round-1/` holds the runs of 2026-11-13 (answer-1), including the failed first runs and the diffs between runs. `round-2/` holds the re-runs of 2026-11-25 (answer-2), with the diffs of the six scripts changed since round 1. `round-3/` holds the re-runs of 2026-11-26 (answer-3) into an emptied output directory, the two runs of `compare_r3.py`, the round-3 lint and its two outputs, the bookkeeping files of the run (`checks_status.txt`, `*.exit`) and the line diff `diff_answer_2_3.txt` of answer-2 against answer-3. `spectrum.jsonl` and `spectrum_small.jsonl` in each round are the production data; rounds 2 and 3 reproduce round 1 bitwise (`compare_runs.out`, `compare_r3.out`). The `assembly/` subfolders contain the fragments and the script that assembled each answer. `log/` holds the scripts /log ran.

The scripts refer to each other and to their outputs by relative paths of the solver's working directories (`code/`, `out/`, and for rounds 2 and 3 the parent round's folders). To re-run them, restore that layout: a round's scripts in `code/`, its outputs in `out/`.

Original output filenames:

""" + "\n".join(tab) + """

Execution environment: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy and mpmath as printed in the scripts' headers, pandoc and pdfTeX as in `log/latexmk.out`. Audit 1 executed independent code of its own (not included here; described in `audits/audit-report-1.md`, pass 6b). Audit 2 did not re-execute the production runs or `check_b.py`.
"""
(A/'README.md').write_text(readme, encoding='utf-8')
n = sum(1 for _ in A.rglob('*') if _.is_file())
print("assets/code files:", n, {k: len(v) for k, v in rows.items()})
