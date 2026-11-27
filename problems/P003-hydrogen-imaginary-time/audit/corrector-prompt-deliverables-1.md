<!-- Gemini deliverables audit, round 1: Part B (corrector prompt), verbatim, as pasted by the user on 2026-11-27.
     Answered in response-to-audit-deliverables-1.md. -->

### Part B — Corrector prompt

Round 1 deliverables audit. Verdict: `ACCEPT-WITH-FIXES`.

Address each finding below across the three deliverable documents (`article/article.tex`, `article/ai-use.tex`, `montecarlo/docs/code-guide.tex`) and `montecarlo/README.md` as applicable, recompile the PDFs, and provide a `Response to deliverables audit 1` table with one row per finding id (`D1.1`–`D1.11`): accepted / rejected / partial, what changed, and where.

**D1.1**
- **severity:** `MINOR`
- **location:** `article/article.tex` Table 3 (`\label{tab:bias}`, p. 6, row `slice-action quadrature`), Table 2 (`results/tables/budget.tex`, p. 5, row `slice-action quadrature`), and Sec. 4 ("Sampler", p. 3); contradicted by `audit/claude-audit-1.md` (C1.2) and `montecarlo/tests/test_slice_action.py`.
- **claim:** The article contains three internal inconsistencies regarding slice-action quadrature accuracy after audit C1.2: Table 3 still prints the pre-audit result `< 8×10⁻⁸` and criterion `|δI| < 10⁻⁶`; Sec. 4 claims the error is "below $10^{-7}$ except for beads just above the grading threshold" even though C1.2 found `"near"` pairs reach `5.4×10⁻⁷`; and Table 2 lists the energy budget entry as `< 0.01` ($\times 10^{-4}$ hartree, i.e., `< 10⁻⁶` hartree) while Sec. 4 estimates the energy shift as "at most $3.2\times 10^{-6}$ hartree at $\dt=1/32$" (`0.032 × 10⁻⁴` hartree).
- **evidence:** `article/article.tex` line 188 prints `|\delta I|<10^{-6}` and `<8\times10^{-8}` verbatim. `audit/claude-audit-1.md` C1.2 records that at $\rho=0.41, \dt=1/2$ the error reaches `1.8×10⁻⁶` (violating `< 10⁻⁶`, which is why `test_slice_action.py` raised the threshold test tolerance to `5e-6`) and `"near"` pairs reach `5.4×10⁻⁷` (exceeding `10⁻⁷`). `results/tables/budget.tex` prints `< 0.01` ($\times 10^{-4}$), three times smaller than Sec. 4's `3.2×10⁻⁶` hartree bound.
- **test:** Reconcile the quadrature accuracy bound, test criterion, and energy-shift budget entry across Sec. 4, Table 2, Table 3, and `code-guide.tex` so all four agree with C1.2's measured errors (`≤ 2×10⁻⁶` overall, `≤ 6×10⁻⁷` on near-nucleus pairs, and `≤ 10⁻⁷` on typical pairs if supported by `a_slice_action.out`) and with the resulting energy-shift bound at $\dt=1/32$.
- **fix_supplied:** no

**D1.2**
- **severity:** `MINOR`
- **location:** `montecarlo/docs/code-guide.tex`, Sec. 5 ("Running it", p. 4, paragraph 1); contradicted by `montecarlo/hydrogen_pigs/sampler.py` (`RunResult.save`, lines 216–226, and `load_result`, line 237) and `audit/response-to-audit-results-1.md` (F1.2).
- **claim:** The code guide falsely states that a saved run file holds the final paths (`A saved run holds the per-chain block averages (outs, ...), the middle-bead histograms (hists), the acceptance counts, the final paths and the parameters`).
- **evidence:** In `montecarlo/hydrogen_pigs/sampler.py`, `RunResult.save` writes only `outs`, `hists`, `accs`, `M`, `lseg`, `elapsed`, and `params` to the `.npz` archive; `final_paths` is not saved, and `load_result` populates `final_paths` with `np.empty(0)`. `response-to-audit-results-1.md` (F1.2) likewise notes that raw files keep block averages, not bead positions.
- **test:** Verify the exact keys written by `RunResult.save` in `sampler.py` and make Sec. 5 match them (distinguishing the in-memory `RunResult`, which has `final_paths`, from the saved `.npz` file, which does not).
- **fix_supplied:** no

**D1.3**
- **severity:** `MINOR`
- **location:** `article/ai-use.tex`, "Roles" paragraph (p. 1); contradicted by `article/article.tex`, Sec. 7 ("AI assistance and deviations from the plan", p. 6).
- **claim:** The AI-use note states that Claude Opus 5.5 solved "each subproblem in a clean context, without the project, the paper or earlier answers", which contradicts the article's disclosure that S01 was solved in a session attached to the project.
- **evidence:** `article/ai-use.tex` line 21: `Claude Opus 5.5 solved each subproblem in a clean context, without the project, the paper or earlier answers.` `article/article.tex` line 231: `Subproblems S01--S04 were solved by Claude Opus 5.5 (S01 in a session attached to the project, S02--S04 in a clean context)`.
- **test:** Check `S01/meta.yaml` (or `article.tex` Sec. 7) and qualify the Roles sentence in `ai-use.tex` so it accurately reflects S01's project-attached context.
- **fix_supplied:** no

**D1.4**
- **severity:** `MINOR`
- **location:** `article/article.tex`, Sec. 1 (p. 1, citing `[2, 3]`) and References `[3]` (p. 6).
- **claim:** Reference `[3]` cites `ch. 8` of R. Shankar, *Principles of Quantum Mechanics*, 2nd ed. (Plenum, 1994) for imaginary-time projection $e^{-\tau H}$, but Shankar's imaginary-time path-integral formalism is in Chapter 21 (§21.2), not Chapter 8.
- **evidence:** Web verification (`{ver: tool}`) of Shankar's 2nd edition preface and table of contents confirms that Chapter 8 ("The Path Integral Formulation of Quantum Theory") covers only the real-time path integral recipe, whereas imaginary-time path integrals ($e^{-\tau H}$ and statistical mechanics) are introduced in Chapter 21 ("Path Integrals—II"), §21.2 ("Imaginary Time Formalism").
- **test:** Update the locator of `[3]` to `ch. 21, §21.2` (and optionally add a chapter locator, e.g., ch. 10, to Feynman & Hibbs `[2]`).
- **fix_supplied:** no

**D1.5**
- **severity:** `MINOR`
- **location:** `article/article.tex`, Sec. 7 ("AI assistance and deviations from the plan", p. 6); `article/ai-use.tex`, "Where it helped" bullet 4 (p. 1); `montecarlo/README.md`, "Provenance" (lines 153–157); compared against `audit/claude-audit-1.md` ("How this audit was done, and how independent it is").
- **claim:** The article and AI-use note overstate the independence of the Claude results audit by presenting it simply as "a separate Claude agent without access to that session" / one of "Two independent audits", while `montecarlo/README.md` Provenance omits the Claude audit altogether.
- **evidence:** `audit/claude-audit-1.md` explicitly discloses that the fresh agent `[A]` was stopped twice before writing a report, that the author (PI) ran two of its scripts (including `g_stats.py`, which produced C1.1) and compiled the report, and that several passes (including C1.3) were author self-review `[S]` ("weaker evidence"). Meanwhile `montecarlo/README.md` lines 155–156 credit only "The Gemini audit of 2026-11-27" (which executed no code), despite citing `audit C1.2` in its own Tests table.
- **test:** Note in `article.tex` Sec. 7 and `ai-use.tex` that `claude-audit-1.md` combined scripts from a fresh Claude agent with author-compiled reporting/self-review (referencing its header), and add the Claude audit to `montecarlo/README.md` Provenance to match `code-guide.tex` Sec. 7.
- **fix_supplied:** no

**D1.6**
- **severity:** `MINOR`
- **location:** `article/article.tex`, Sec. 5 ("Radial density", p. 5); compared against `results/tables/numbers.tex` (`\rEndLast`) and `results/analyze.out` §1 and §5.
- **claim:** The phrase "The mixed end-bead value at the same $\dt$ is $1.672(4)$ (Fig. 8)" is misleading because `1.672(4)` is from the $\dt=1/8$ radial run, whereas the immediately preceding $\dt$ discussed in the paragraph is $\dt=1/16$ (followed by the three-point extrapolation $\dt=1/4, 1/8, 1/16$).
- **evidence:** In `results/analyze.out` §1 & §5, `R_a0.8_dt0.125_T32` ($\dt=1/8$) has `r_end = 1.6720 ± 0.0036` (`1.672(4)`), while `R_a0.8_dt0.0625_T32` ($\dt=1/16$) has `r_end = 1.6693 ± 0.0032` (`1.669(3)`).
- **test:** State explicitly that `1.672(4)` is the mixed end-bead value at $\dt=1/8$ (matching Fig. 7's $\dt=1/8$).
- **fix_supplied:** no

**D1.7**
- **severity:** `MINOR`
- **location:** `article/article.tex`, Sec. 5 ("Sampler against predictions", p. 3); compared against `results/analyze.out` §1, Fig. 5, and `audit/claude-audit-1.md` (C1.4).
- **claim:** The text describes the 84 comparisons as "energies and middle-bead moments", omitting the 16 `end ⟨r⟩` comparisons included in the 84 and plotted in Fig. 5; it also omits audit C1.4's finding that two of the five $|z|>2$ points come from an under-equilibrated short control run (`Cc_prim_eta0.3`).
- **evidence:** Counting rows in `results/analyze.out` §1 (excluding zero-variance `Cb_exact_dt0.125`) gives 18 `E_mix` + 16 `r_end` + 50 middle-bead moments = 84 (matching all five rows of Fig. 5). The five $|z|>2$ comparisons are `E2_a1.2_dt0.5` (`r_mid`, `invr_mid`, `r2_mid`) and `Cc_prim_eta0.3` (`r_mid` at $z=-2.29$, `r2_mid` at $z=-2.67$), where `claude-audit-1.md` C1.4 found warm-up drift $z=-3.4$ for `r_mid`.
- **test:** Include `end ⟨r⟩` in the description of the 84 comparisons, and note (e.g., in Sec. 5 or Controls) that the short `Cc_prim_eta0.3` control was only sized for `E_mix` (audit C1.4).
- **fix_supplied:** no

**D1.8**
- **severity:** `MINOR`
- **location:** `article/ai-use.tex`, "The paper folder", "The loop", "Where it helped", and "Limits" (p. 1); compared against `paper/kole-deraedt-2001/errata.md`, `PLAN.md` §4.4, `/templates/CONVENTIONS.md` §4, `audit/claude-audit-1/g_stats.out` §4, and `/index.yaml`.
- **claim:** Four small factual imprecisions appear in `ai-use.tex`: (a) claiming all 17 entries of the discrepancy ledger were "found on reading, each assigned to the chunk that should settle it"; (b) stating "the error budget covers 90% instead of 68%" without stating the conditioning on selecting the joint $p=1,2$ fit; (c) omitting `QUESTION` from the parenthetical list of finding severities; and (d) stating "in S01–S03 the `[FOCUS]` block went out empty" when `/index.yaml` does not confirm this for S03.
- **evidence:** (a) `errata.md` and `PLAN.md` §4.4 show 16 candidate discrepancies found on reading (`E1`–`E16`), whereas `E17` (ref. [11] page number) was already confirmed in the proposal and is marked `settled by: done`. (b) `g_stats.out` §4 gives `0.950` (95%) coverage unconditionally across all 2000 replications and `0.897` (90%) conditioned on selecting $p=1,2$ (`article.tex` states the condition; `ai-use.tex` drops it). (c) `CONVENTIONS.md` §4 defines five severities including `QUESTION`, and two rows of `ai-use.tex`'s own table list `1 question`. (d) `/index.yaml` confirms empty `[FOCUS]` / `not-run` for S01 and S02, but records `perturbation_test: unknown` for S03. (Additionally, "four files in `paper/kole-deraedt-2001/`" cannot be verified from the bundle, which contains `chunks.md` and `errata.md`.)
- **test:** Reconcile (a)–(c) with `errata.md`, `g_stats.out`, and `CONVENTIONS.md`, and verify from `S03`'s audit prompt whether `[FOCUS]` was in fact empty before asserting it for S03.
- **fix_supplied:** no

**D1.9**
- **severity:** `MINOR`
- **location:** `article/article.tex`, Sec. 3 (p. 2, "and asymptotic orders $3/2$ and $2$ (S04)"), Sec. 6 (p. 6, "is $3/2$ for the $s$-state eigenvalues asymptotically (S04)"), and Sec. 5 ("Controls", p. 3, "$e^{\dt/\eta}\ge\lambda_0\ge Ce^{\dt/\eta}\eta^3$"); compared against `/index.yaml` (`P003.S04`) and `S04-coulomb-slice-weight/assets/code/round-3/make_tables.out` Table 6.
- **claim:** Two mathematical statements omit necessary qualifications: (a) S04 did not prove asymptotic orders $3/2$ and $2$ analytically—its Table 6 reaches local slopes of $1.40$ ($s$) and $1.96$–$1.99$ ($l\ge 1$) and `/index.yaml` describes them as "extrapolated 3/2 and 2"; (b) in $e^{\dt/\eta}\ge\lambda_0\ge Ce^{\dt/\eta}\eta^3$, the constant $C$ depends on $\dt$ (scaling as $\dt^{-3/2}$ with dimensions of inverse volume) and the lower bound holds for small $\eta$ at fixed $\dt$, not uniformly as $\dt\to 0$.
- **evidence:** `make_tables.out` Table 6 shows $p_k = 1.4003$ ($1s$) and $1.9599$ ($2p$) at the smallest $\tau$, and `/index.yaml` (`P003.S04`) states `extrapolated 3/2 and 2`. For (b), the Rayleigh-Ritz bound with $\mathbf{1}_{B_\eta}/\sqrt{|B_\eta|}$ gives $\lambda_0 \ge \frac{4\pi}{3}(2\pi\dt)^{-3/2} e^{-2\eta^2/\dt} e^{\dt/\eta}\eta^3$, where $e^{-2\eta^2/\dt}\to 0$ if $\dt\to 0$ at fixed $\eta$.
- **test:** Qualify S04's asymptotic orders in Secs. 3 and 6 as numerically extrapolated, and specify in Sec. 5 that $C=C(\dt)>0$ holds for small $\eta$ at fixed $\dt$.
- **fix_supplied:** no

**D1.10**
- **severity:** `NIT`
- **location:** `article/article.tex`, Table 3 (`\label{tab:bias}`, p. 6), Fig. 1 (`\label{fig:prim}`, p. 1), Figs. 2–3 (`\label{fig:spectrum}`, `\label{fig:slice}`, p. 2).
- **claim:** Table 3 is never referenced anywhere in the text of `article.tex`, and Figs. 1–3 are referenced out of numerical order.
- **evidence:** Searching `article/article.tex` shows zero occurrences of `\ref{tab:bias}`. Fig. 1 is placed in Sec. 2 (p. 1) but first cited in Sec. 5 (p. 3) after Figs. 2–4; in Sec. 3 (p. 2), `Figure~\ref{fig:slice}` (Fig. 3) is cited before `Figure~\ref{fig:spectrum}` (Fig. 2).
- **test:** Add an explicit reference to Table 3 (`Table~\ref{tab:bias}`) in Sec. 5 (or Sec. 1), and reorder `fig:slice` before `fig:spectrum` (and either mention Fig. 1 in Sec. 2 or move its float to Sec. 5).
- **fix_supplied:** no

**D1.11**
- **severity:** `NIT`
- **location:** `article/article.tex` (Sec. 5, Table 2, Fig. 5); `montecarlo/docs/code-guide.tex` (Sec. 3, Sec. 5, Sec. 6); `montecarlo/README.md` (Tests table).
- **claim:** Minor presentation, notation, and typo issues across the documents (collapsed):
  1. `article.tex` Sec. 5 ("Controls", line 127): stray comma before `(Fig.~\ref{fig:prim})` (`and $10^{-3}$, (Fig.~\ref{fig:prim})`).
  2. `article.tex` Sec. 5 ("Controls", line 127): notation switches from $E_{\rm eig}$ (Fig. 1 and preceding sentence) to plain $E$ in `$\eta E = -0.92$, and $\eta E \to -1$`.
  3. `article.tex` Table 2 (`budget.tex`): rounded entries sum in quadrature to `22.1`, while the table prints `22.2` from unrounded values without a rounding note (Claude C1.6).
  4. `article.pdf` Fig. 5 (`fig5_z_scores.pdf`, p. 4): annotation `α=1.2, Δτ=1/2; repeat with 4× statistics: z=-0.8` overlaps plotted circles on the `mid ⟨1/r⟩` and `mid ⟨r⟩` rows.
  5. `code-guide.tex` Sec. 5 (p. 3): code snippet imports `OBS_R_MID` without using it.
  6. `code-guide.tex` Sec. 3 eq. (5) and inline text: missing parentheses around compound denominators `4D\dt` and `2D\dt` (`e^{-(r-r')^2/4D\dt}`, `v=rr'(1-\mu)/2D\dt`); minor cross-document symbol changes (`\mathbf{m}(u)` vs `\mathbf{a}(t)` for bridge mean; `l` vs `s` vs `seg` for segment slices).
  7. `code-guide.tex` Sec. 6 table omits that `test_slice_action.py` also tests the primitive and free actions, while `montecarlo/README.md` lists `—` under "what it would not catch" for `test_slice_action.py` (whereas `code-guide.tex` properly lists "an error in the definition of the action itself").
- **evidence:** Direct inspection of the `.tex` files, `README.md`, and `article.pdf` p. 4.
- **test:** Clean up items 1–7 in the revision pass (optional for items 3, 4, 6 if layout/figure regeneration is constrained).
- **fix_supplied:** no

**Frozen (Do not rewrite these. If you believe one is wrong, raise it as a rebuttal rather than editing it.):**
- `article/article.tex` Sec. 2 (primitive divergence proof, Kato-class and product-formula argument) and Sec. 3 up to the $s$-level ratios (Kole–De Raedt slice weight, uniform bound $\sqrt{2\pi\dt}$, normalisability of $A_M$, non-normalisability of the closed-path trace, and the numerical S04 ratios `8.47:1:0.294`, `8.14:1:0.295`, `8.05`, and `73`).
- `article/article.tex` Sec. 4 radial kernel formula $K_0(r,r')$, Sec. 5 F1.1 histogram covariance numbers (`17.6`, `0.57`/`0.51`, `87`, `3×10⁻⁶`/`0.023`, `3.1`, `8--10`), F1.2 cut-Hamiltonian mixed energies (`-0.4646`, `-0.5009`), C1.1 budget calibration (`90%`, `±8×10⁻⁴`, `1.2σ`), Table 1, and Sec. 6 Table II limit wording and bias numbers (`1.5×10⁻³`, `3.5×10⁻³`, `6.2×10⁻⁴`, `1.4×10⁻³`).
- `article/ai-use.tex` verdict table (all 6 rows match `/index.yaml` and the two audit reports), claim/chunk counts (`43`, `15`), `84` comparisons, `19` runs, `71` tests, and timeline ("about a day and a half").
- `montecarlo/docs/code-guide.tex` Secs. 1–4 and 6–7 mathematical derivations ($t=\sin^2(\varphi/2)$ substitution and Jacobian, Lévy-bridge mean and variance, detailed-balance argument, radial kernel eq. (5), oscillator and free-particle recurrences, seed formula `100003 S + c`, sweep structure, and test count `70`/`71`).

If you believe a finding is mistaken, do not comply with it. Under that finding's id, write a rebuttal with an argument or a computation. A point you concede and a point you contest must be visibly different in your reply. Agreeing with a wrong finding costs more than disagreeing with a right one, because the next round will not catch it.