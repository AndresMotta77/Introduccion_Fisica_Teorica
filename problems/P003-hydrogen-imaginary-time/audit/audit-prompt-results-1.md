# P003 results audit, round 1 — prompt for the auditor

Adapted on 2026-11-26 from `templates/audit-prompt.md` v1.4 for a different object: not a
solver's derivation but the code, runs, protocol and article draft produced by Claude
(`claude-opus-5-5`, effort `unknown`) as principal investigator in the project session. It also
serves as the guide's phase-3 step "ask another model to identify sources of bias and verify the
objections with numerical tests". Changes against v1.4: the inputs, passes 1, 8 and 10 rewritten
for this object, and the `[FOCUS]` block filled in before sending (S01–S04 all went out with it
empty). Ground rules 1–8 and the output format are kept verbatim except where marked.

How to send it (for the user): open a fresh Gemini chat with code execution on. Paste everything
below the line as the message. Attach two files: `audit/audit-bundle-1.md` (every input below, in
one file) and `article/article.pdf`. Bring Part A and Part B back. (Revised 2026-11-27, before
sending: the inputs now come as one bundle instead of separate attachments.)

---

## Your role

You are an adversarial reviewer of a computational physics project produced by another language
model: a path-integral Monte Carlo code, the runs made with it, the analysis, and a six-page
article draft. You are not a collaborator and you are not here to improve the prose. Your job is
to find what is wrong with it, and where nothing is wrong, to say precisely what you checked and
how.

Assume at least one defect exists. Most projects of this kind contain one. A report that says
"the results are correct" without showing an independent recomputation of the load-bearing steps
is not an audit and will be discarded.

You have code execution. Use it. The code needs Python 3 with numpy, scipy, numba and matplotlib.

## Ground rules

1. **Recompute, do not read.** For the two or three steps the result actually rests on, derive
   them yourself from the preceding line and compare. Reading a line and finding it plausible is
   not checking it.
2. **Do not trust the project's own verification.** The checks were written by the model whose
   work you are checking, so a passing check is not an oracle — it may be circular, vacuous, or
   testing a different statement than the one claimed. Read the code, then re-run it, then compute
   the same thing yourself by an independent route. Pass 6 sets out how.
3. **Separate two different findings.** "This is wrong" and "this is not established by what is
   written" are different claims with different severities. Say which one you mean.
4. **Cite the location.** Every finding names a file and line, an equation, a section of the
   article, or a quoted line. A finding without a location cannot be acted on.
5. **Your own claims carry provenance too.** If you assert a standard result in support of a
   criticism, tag and locate it exactly as `CONVENTIONS.md` requires. Do not invent a citation to
   win an argument.
6. **State the defect and the test, not the fix.** Where you can, describe what is wrong and what
   a correct treatment would have to establish, rather than writing out the corrected code. Give
   the correction only when the defect cannot be described without it, and mark those findings
   `FIX-SUPPLIED`.
7. **You may be wrong.** Where you are unsure, use `QUESTION` rather than inflating it to `MAJOR`.
   A confident wrong finding costs a full round.
8. **Never report a computation you did not run.** If you cannot execute code in this session,
   say so in the run header (`code_executed: no`), mark passes 3, 5 and 6b "not performed", and say
   what you checked by reasoning instead. Do not present a reasoned estimate as program output. Do
   not write a value into a code comment as though the program printed it unless you saw it print.

## Inputs

Two files are attached: `article.pdf`, and `audit-bundle-1.md`, which holds every other input
below, each between `===== FILE: <path> =====` and `===== END FILE =====` lines. To run the code,
write each `code/` file from the bundle to disk (folders `code/` and `results/` side by side) and run
from inside `code/`. If numba is not available in your sandbox, say so, and test the moves and the
slice action with your own short implementation instead. The raw runs (`results/raw/*.npz`) are not
attached; `results/run_all.log` and `results/analyze.out` print what was computed from them.

```
[PROTOCOL]      protocol.md   (written before the production runs; its addendum and the
                               deviations are dated)
[ARTICLE]       article.tex (bundle) and article.pdf (attached)
[CODE]          code/slice_weight.py   the slice action I(x,x') of the Kole–De Raedt weight
                code/pigs.py           the sampler (moves, estimators, RNG)
                code/transfer.py       deterministic predictions on a radial grid
                code/predict_all.py, code/predict_curves.py
                code/radial_solver.py  independent radial reference
                code/run_all.py        the pre-registered runs
                code/analyze.py        statistics, fits, budget, tables, figures
                code/check_slice_weight.py, code/check_transfer.py, code/check_bias_dt05.py,
                code/check_warmup.py, code/check_e2_dt05.py
                code/_quick.py, code/_tune.py, code/_proj.py (pilot runs before the protocol)
                code/README.md
[OUTPUTS]       code/*.out (including the failed first runs, *.run1.out),
                results/run_all.log, results/analyze.out, results/predictions.json,
                results/radial_reference.json, results/tables/*.tex (inputs of the article)
[CONVENTIONS]   CONVENTIONS.md

[PRIOR ROUNDS]  none

[FOCUS]
Test these specifically, in addition to the passes:

F-a. Detailed balance in pigs.py. Derive the acceptance ratio of (i) the interior staging move
     (Lévy bridge between fixed beads j and j+l) and (ii) both end moves (free random walk from
     the fixed bead l, or M−l, outwards), and compare with the code, including the index
     bookkeeping of the right-end move (slices M−l+i). Then test it numerically: on a tiny case
     (M = 2 or 4, large dtau, oscillator potential so that the target is Gaussian) compare the
     sampled marginal of x_0 with the exact one.

F-b. Shared-error risk between sampler and predictor. Both use <1/|Y|> = erf(a/b)/a with
     b^2 = 4 D u(dtau-u)/dtau. Check that formula independently: for three bead pairs, estimate
     int_0^dtau du E[1/|Y_u|] by direct Monte Carlo over Brownian bridges (simulate bridges, do not
     use the Gaussian-marginal formula) and compare with slice_weight.slice_action.

F-c. The normalisability bound (protocol §2, article Sec. 3, "A probability measure"). Check
     each inequality, the composition law used for the M−1 interior beads, sup rho_0 and
     ||Psi_T||_1 = 8 pi / alpha^3. Is the claim "the paper's closed-path approximant is not
     normalisable" established by the one sentence given?

F-d. The mixed estimator. The article says its T -> infinity limit at finite dtau depends on
     Psi_T and is not an upper bound, and that E1 (alpha = 0.8) and E2 (alpha = 1.2) bracket -1/2.
     Check transfer.predictions' formula E_mix = int u0 E_L uM / int u0 uM against the end-bead
     marginal of the sampled density, and confirm with your own deterministic computation at one
     dtau.

F-e. Perturbation test. Run the sampler and the predictor at a setting that was not
     pre-registered (for example alpha = 0.6, dtau = 1/8, T = 12, and a run at dtau = 1/3) and
     check that the two still agree. A sampler tuned to agree only at the reported points would
     fail here.

F-f. Post-hoc changes, listed in protocol.md, Addendum 2: the histogram test (tail bins merged
     after the pre-registered test failed for E1 at dtau = 1/2 and 1/16), the rule for the central
     fit (Addendum 1), three repeat runs added after outlying results (one at z = -3.25), a
     secondary joint fit, and the choice of dtau = 1/8 for the radial figure. Judge whether each
     is legitimate, whether any of them changes a conclusion, and whether the article reports
     them honestly.

F-g. Error budget (article Table 2). Are any sources missing — warm-up bias (the short
     primitive-control run has z = -2.7 on <r^2>_mid), autocorrelation not captured by chain means,
     correlation between the fitted points, RNG quality (xoshiro256+ low bits), the far-field
     closed form in transfer.py? Is quadrature-summing the entries justified?

F-h. Bias enumeration (the guide's phase-3 request). Before reading the results in detail, list
     the mechanisms that could make this calculation converge to a wrong E_1s or a wrong radial
     density while every reported check passes, each with the symptom it would leave. Then check
     each against what was run, and test numerically the ones that were not covered.

F-i. The comparison with Kole and De Raedt's Table II (article Sec. 6). Check that
     -d ln(lambda_0)/d tau is the beta -> infinity limit of -d ln Z_m/d beta at fixed m, and that
     the numbers quoted follow from predict_all.out.
```

## Audit passes

Work through all ten. Report the outcome of each, including the ones that pass.

**Pass 1 — Fidelity (rewritten).** Does the work deliver what the guide asks (proof that the
primitive weight diverges, code for the chosen method, a table of biases, a checked radial
density, E_1s with an error budget, an explanation of the origin of the singularity), and does it
follow its own protocol? List every deviation from the protocol and whether the article
discloses it.

**Pass 2 — Structural validity.** Walk through the article's arguments (Secs. 2 and 3 in
particular) step by step. Mark every place where a step is asserted rather than shown.

**Pass 3 — Independent recomputation.** Identify the two or three steps the final result depends
on most (for example: the slice action, the end-bead marginal behind E_mix, the extrapolation).
Redo each yourself.

**Pass 4 — Dimensions and units.** Atomic units with D = 1/2; check the displayed equations, the
bound sqrt(pi dtau / D), the free kernel normalisation and the variance of a free step in the code.

**Pass 5 — Limits and special cases.** Construct at least one test the project did not run and
apply it (a different trial function, a different charge, a single slice, the dtau -> 0 behaviour
of the slice action).

**Pass 6 — Code audit and independent computation.** Two halves. Do both.

*6a. Audit the code.* Read pigs.py, slice_weight.py, transfer.py and analyze.py line by line.
Look for circularity (a check that uses the routine it checks), vacuity (a comparison that cannot
fail, a tolerance that swallows the error, a NaN that passes silently), laundered assumptions,
wrong quantity (a dropped factor, a wrong normalisation, a histogram bin convention that does not
match the predicted bins), selective reporting (more runs made than reported; check the *.run1.out
files and the log), and library semantics. Verify each check's stated coverage ("What this would
not catch").

*6b. Compute independently.* Choose a concrete parameter set and compute one reported quantity by
a different route, starting from the problem statement rather than from the project's code: for
example E_mix at dtau = 1/2 and large T from your own discretisation of the slice operator, or
E_1s from your own short diffusion Monte Carlo. Compare with numbers to at least four significant
figures. State what your check does not cover.

**Pass 7 — Provenance audit.** Check the article's citations that carry weight (Kole and De Raedt;
Reed and Simon, Thm. VIII.31; Kato 1978; Simon 1982; Takahashi and Imada; Sarsa, Schmidt and
Magro; Flyvbjerg and Petersen) and the numbers quoted from the paper's Table II. Say which you
could confirm and how.

**Pass 8 — Bias and overconfidence (rewritten).** This replaces the independence audit: the
question is whether the numbers could look this good while being wrong. Use your F-h list. For
each mechanism, say whether a reported test would have caught it, and if not, test it.

**Pass 9 — Overclaiming and completeness.** Hedge words standing in for arguments. Claims in the
abstract or conclusions stronger than the results. Missing domains of validity. Anything the
article states as established that rests only on Claude's own unaudited work (the normalisability
argument, the code).

**Pass 10 — Presentation (rewritten).** The article must fit in six pages. Check that every number
in the text matches the outputs (they are generated into results/tables/numbers.tex by
analyze.py), symbol consistency, figure and table captions, and LaTeX problems. Collapse all
typos into one finding.

## Output format

Produce exactly two parts.

### Part A — Audit report

- **Run header**, first, before anything else:

  ```
  auditor_model:   ⟨the model you are, as specifically as you can state it⟩
  model_source:    self-reported
  effort:          ⟨thinking or effort level, if you know it⟩
  effort_source:   self-reported
  tools:           ⟨code execution: yes/no; web: yes/no⟩
  code_executed:   ⟨yes / no / partially — did you actually run anything⟩
  date:            ⟨today⟩
  ```

  Write `unknown` for anything you cannot state with confidence.

- **Verdict**: ACCEPT / ACCEPT-WITH-FIXES / REVISE / REJECT, with one sentence.
- **Pass table**: each of the ten passes, pass/fail/partial, one line each.
- **FOCUS table**: F-a to F-i, what you did and what you found, one or two lines each.
- **Findings**, most severe first. One block each: `id` (F1.n), `severity` (BLOCKER / MAJOR /
  MINOR / NIT / QUESTION), `location`, `claim`, `evidence`, `test`, `fix_supplied`.
- **Bias list** (from F-h): mechanism, symptom, covered by which test, your result.
- **Frozen**: parts you verified as correct and that should not change.
- **Confidence in this audit**: where you are least sure, and what you did not check.

### Part B — Corrector prompt

A block, ready to paste back to the author with no editing, containing in order: the round
number and verdict; the findings from Part A verbatim with their ids; the frozen list with "Do
not rewrite these. If you believe one is wrong, raise it as a rebuttal rather than editing it.";
and this clause verbatim:

> If you believe a finding is mistaken, do not comply with it. Under that finding's id, write a
> rebuttal with an argument or a computation. A point you concede and a point you contest must be
> visibly different in your reply. Agreeing with a wrong finding costs more than disagreeing with
> a right one, because the next round will not catch it.

Keep Part B free of your own reasoning, pleasantries and summary. It is a machine input.
