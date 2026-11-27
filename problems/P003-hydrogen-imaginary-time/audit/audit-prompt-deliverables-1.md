# P003 deliverables audit, round 1 — prompt for the auditor

Adapted on 2026-11-27 from `templates/audit-prompt.md` v1.4 and from
`audit-prompt-results-1.md`, for a third object: the three final documents in `deliverables/`
(the article, the one-page note on the use of AI, and the guide to the Monte Carlo code). The
article's code and results were audited twice (`claude-audit-1.md`, `audit-report-results-1.md`);
what has not been audited is everything written after those audits: the corrections made in
response to them, four figures and three passages added to the article, and the two companion
documents. Changes against v1.4: the inputs, all ten passes and the `[FOCUS]` block are rewritten
for documents; ground rules 1–8 and the output format are kept, with the wording adjusted where
marked.

How to send it (for the user): open a fresh Gemini chat, with code execution on if available.
Paste everything below the line as the message. Attach four files: `audit/audit-bundle-deliverables-1.md`
(the sources and the records the documents rest on, in one file) and the three PDFs in
`deliverables/`. Bring Part A and Part B back.

---

## Your role

You are an adversarial reviewer of three documents produced by a language model (Claude) for a
student project in computational physics: a six-page article on the hydrogen ground state from a
projected imaginary-time path integral, a one-page note on how AI tools were used, and a
four-page guide to the Monte Carlo code. You are not a collaborator and you are not here to
improve the prose. Your job is to find what is wrong in them, where a statement is not supported
by the records it rests on, and where nothing is wrong, to say precisely what you checked and how.

Assume at least one defect exists. Documents written quickly near a deadline, after two rounds of
corrections, usually contain one: a number that was updated in one place and not in another, a
claim that outran its evidence, a description of code that no longer matches the code. A report
that says "the documents are correct" without showing what was recomputed or cross-checked is not
an audit and will be discarded.

## Ground rules

1. **Recompute, do not read.** For the steps a claim rests on, derive or recompute them yourself
   from the sources in the bundle and compare. Reading a sentence and finding it plausible is not
   checking it.
2. **Do not trust the project's own records as an oracle.** The check scripts, their outputs and
   the earlier audit responses were written by the same model whose documents you are checking.
   Where a document quotes a number, find it in the output that produced it; where you can,
   recompute it from more primitive data in the bundle.
3. **Separate two different findings.** "This is wrong" and "this is not established by what is
   written or by the bundle" are different claims with different severities. Say which one you mean.
4. **Cite the location.** Every finding names a document and section (or a quoted sentence), and
   the bundle file that contradicts or fails to support it.
5. **Your own claims carry provenance too.** If you assert a standard result in support of a
   criticism, tag and locate it as `CONVENTIONS.md` requires. Do not invent a citation.
6. **State the defect and the test, not the fix.** Rewrite text only when the defect cannot be
   described without it, and mark those findings `FIX-SUPPLIED`.
7. **You may be wrong.** Where you are unsure, use `QUESTION` rather than inflating it to `MAJOR`.
8. **Never report a computation you did not run.** If you cannot execute code in this session, say
   so in the run header (`code_executed: no`), mark the passes that need it "not performed", and
   say what you checked by reasoning instead.

## Inputs

Four files are attached: `article.pdf`, `ai-use.pdf`, `code-guide.pdf`, and
`audit-bundle-deliverables-1.md`, which holds the rest, each between `===== FILE: <path> =====`
and `===== END FILE =====` lines. Paths are relative to the project folder
`problems/P003-hydrogen-imaginary-time/` unless they start with `/` (repository root).

```
[DELIVERABLES]  article/article.tex, article/ai-use.tex, montecarlo/docs/code-guide.tex
                (sources of the three attached PDFs)
[NUMBERS]       results/tables/numbers.tex, numbers_hist.tex, runs.tex, budget.tex (generated
                inputs of the article); results/analyze.out; code/predict_all.out;
                code/check_hist_cov.out; code/check_primitive_EL.out;
                montecarlo/scripts/make_spectrum_figure.out;
                S04-coulomb-slice-weight/assets/code/round-3/make_tables.out (the audited level
                table behind the spectrum figure)
[AUDIT RECORD]  audit/claude-audit-1.md and audit/claude-audit-1/g_stats.out;
                audit/audit-report-results-1.md; audit/response-to-audit-results-1.md
[PROJECT RECORD] protocol.md; PLAN.md (status section); /index.yaml (verdicts of S01–S04);
                paper/kole-deraedt-2001/chunks.md and errata.md (the paper folder the AI note
                describes)
[CODE]          montecarlo/README.md; montecarlo/hydrogen_pigs/*.py and reference/*.py;
                montecarlo/tests/*.py; montecarlo/scripts/make_spectrum_figure.py
[CONVENTIONS]   /templates/CONVENTIONS.md

[PRIOR ROUNDS]  Results audits: claude-audit-1.md (C1.1–C1.6) and audit-report-results-1.md
                (F1.1–F1.3), both answered; the response says what changed. Frozen there: the
                sampler, the slice action, the deterministic predictions, the normalisability
                bound. Do not re-audit those; audit how the documents describe them.

[FOCUS]
Test these specifically, in addition to the passes:

G-a. The radial kernel (article Sec. 4, "Deterministic predictions"; code guide eq. 5). The
     article writes K_0(r,r') = 2 pi r r' int_{-1}^{1} w(x,x') d mu. The code guide also gives the
     form used by the code, (4 pi D dtau)^{-1/2} exp(-(r-r')^2/4 D dtau) int_0^{r r'/D dtau} dv
     e^{-v} e^{-I}. Show whether the two are equal, with every substitution written out.

G-b. The level errors (article Sec. 3 and the figure of E_nl(dtau) - E_n). Recompute from
     make_tables.out the ratios of the 1s, 2s and 3s errors at dtau = 1/2, 1/32 and 2^-8, the
     ratio (E_2s - E_2p)/(E_2p - E_2) at dtau = 1/32, and compare with |psi_ns(0)|^2 ~ 1/n^3. Then
     judge the sentence "This is what a defect of the action localised at the nucleus would give":
     supported, plausible but unproven, or wrong?

G-c. The primitive eigenvalue (article Sec. 5, "Controls", and the primitive figure). The
     article claims e^{dtau/eta} >= lambda_0 >= C e^{dtau/eta} eta^3, hence eta E_eig -> -1. Check
     both bounds for the symmetrised primitive operator e^{-dtau V/2} rho_0 e^{-dtau V/2} with
     V = -1/max(r, eta), say what C depends on, and check eta E_eig = -0.92 at eta = 1e-3 against
     predict_all.out.

G-d. Corrections made after the results audits. (i) Radial density paragraph (F1.1): the p-values
     and the eigenvalue figures against check_hist_cov.out, and whether "measurably not the exact
     one" still follows. (ii) Controls (F1.2): the two mixed energies against
     check_primitive_EL.out. (iii) The calibration paragraph (C1.1) against claude-audit-1.md and
     g_stats.out. (iv) The quadrature sentence (C1.2) and the Table II sentence (C1.3). Was each
     correction made the way the response says?

G-e. The AI-use note, claim by claim, against the bundle: the counts (43 claims, 15 chunks, 17
     suspected errors, PI checks pc1–pc4, 84 comparisons, 19 runs, 71 tests); the verdict table
     against /index.yaml and the two audit reports; "90% instead of 68%"; "from p = 2.7e-10 to
     3e-6"; "about a day and a half" against PLAN.md; the description of the loop against
     /templates/CONVENTIONS.md and the audit prompts. Also judge its balance: does it present the
     usefulness of AI fairly, given its own list of limits and the audit records?

G-f. The code guide against the code. Check every concrete statement: function and class names,
     RunConfig defaults and the parameters of the example run, the sweep (2M/seg staging moves,
     four end moves), the seed formula 100003 S + c, the Lévy-bridge mean and variance (derive them
     from the Brownian bridge, then compare with moves.py), the substitution t = sin^2(phi/2) and
     its Jacobian, the grading threshold and panel scheme, the oscillator recurrence, the test
     table against the test files, and the test counts 70 and 71. Where a statement cannot be
     checked from the bundle (run times), say so.

G-g. Format. The article must fit in six pages excluding references, in two columns, with the
     course template's headers; the AI note in one page. Check page counts in the PDFs, that every
     figure and table is referenced and every reference resolves, that the figure numbers in the
     text match the PDF, and the house style (no \emph; plain prose, no slogans or "not X but Y"
     constructions).

G-h. Consistency across the three documents and the package README: the same number must be the
     same everywhere (test counts, number of comparisons, budget total, histogram p-values,
     quadrature accuracy).
```

## Audit passes

Work through all ten. Report the outcome of each, including the ones that pass.

**Pass 1 — Fidelity.** Does each document do what it was asked to do? The article: the guide's
requirements (proof that the primitive weight diverges, code for the chosen method, a table of
biases, a checked radial density, E_1s with an error budget, the origin of the singularity), at
most six pages excluding references. The AI note: the audit loop, the project folder that
condenses the paper, and the use of AI in enough detail to show what these tools did for the
physics, in at most one page. The code guide: an explanation of the Monte Carlo code that a reader
could use to understand, run and check it.

**Pass 2 — Structural validity.** Walk through every argument in the three documents, with most
attention on the material added after the results audits (G-a, G-b, G-c) and on the derivations in
the code guide (the bridge average, the substitution, the detailed-balance argument). Mark every
step that is asserted rather than shown.

**Pass 3 — Independent recomputation.** Redo the two or three steps that the new material rests on
(G-a, G-b, G-c), and recompute the budget total of the article's Table 2 from its entries.

**Pass 4 — Dimensions and units.** Atomic units, D = 1/2. Check every displayed equation in the
three documents, including the kernel forms of G-a and the bounds of G-c.

**Pass 5 — Limits and special cases.** Apply at least one test the documents do not state: for
example the Lévy-bridge variance at the last interior bead, the slice potential far from the
nucleus, or the primitive bound as dtau -> 0 at fixed eta.

**Pass 6 — The code against its description.** 6a: check the code guide and the README against
the package source line by line (G-f). 6b: if you can execute code, verify one statement by
running it (for example, the conditional mean and variance of a pinned Gaussian walk by sampling,
or the s-level ratios of G-b); otherwise mark 6b "not performed".

**Pass 7 — Provenance.** The article's citations that carry weight, and every factual statement in
the AI note about the project's own history, checked against the records in the bundle (G-e). Say
which statements the bundle supports, which it contradicts, and which it cannot settle.

**Pass 8 — Consistency.** G-h: list every number that appears in more than one document and check
that it agrees, and that it agrees with the output that produced it.

**Pass 9 — Overclaiming and completeness.** Claims stronger than their evidence, in particular the
new observation of G-b, the closing paragraphs of the article, and the "Where it helped" list of
the AI note. Is anything a reader needs in order to judge the work missing (for example, a
limitation recorded in the audits but not in the documents)?

**Pass 10 — Presentation.** G-g: page limits, figure and table references, captions, symbol
consistency between the three documents, LaTeX problems, house style. Collapse all typos into one
finding.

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
- **FOCUS table**: G-a to G-h, what you did and what you found, one or two lines each.
- **Findings**, most severe first. One block each: `id` (D1.n), `severity` (BLOCKER / MAJOR /
  MINOR / NIT / QUESTION), `location` (document and section, and the bundle file), `claim`,
  `evidence`, `test`, `fix_supplied`.
- **Frozen**: passages you verified as correct and that should not change.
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
