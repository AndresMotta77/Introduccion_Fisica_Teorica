<!-- Gemini deliverables audit, round 1: Part A of the auditor's reply, verbatim, as pasted by the user on
     2026-11-27 at 17:17 (-05). Input: audit-prompt-deliverables-1.md with audit-bundle-deliverables-1.md and the
     three PDFs. The header is the auditor's self-report. Response: response-to-audit-deliverables-1.md. -->

### Part A — Audit report

```
auditor_model:   Gemini (exact checkpoint unknown)
model_source:    self-reported
effort:          unknown
effort_source:   self-reported
tools:           code execution: no; web: yes
code_executed:   no
date:            2026-11-27
```

**Verdict:** `ACCEPT-WITH-FIXES` — The new analytical material (radial kernel, S04 $s$-level ratios, primitive eigenvalue bounds), the audit corrections F1.1/F1.2/C1.1/C1.3, and the core code descriptions are sound, but one editing pass is needed to fix nine minor factual/consistency defects (including stale quadrature claims in Table 3/Table 2/Sec. 4, a false claim that `RunResult.save` stores `final_paths`, a clean-context contradiction on S01 between `ai-use.tex` and `article.tex`, and a wrong chapter locator for Shankar) plus two presentation nits.

#### Pass table

| Pass | Outcome | Summary |
|---|---|---|
| Pass 1 — Fidelity | Pass | All three deliverables fulfill their briefs: `article.pdf` covers all guide requirements in 6 pages excluding references; `ai-use.pdf` fits in 1 page; `code-guide.pdf` explains the package in 4 pages. |
| Pass 2 — Structural validity | Pass with findings | Radial kernel (G-a), substitution $t=\sin^2(\varphi/2)$, Lévy bridge, detailed balance, and oscillator recurrence are valid; two minor scope gaps in `article.tex` (asymptotic order $3/2$ stated without "extrapolated"; $\dt$-dependence/domain of $C$ in primitive bound: D1.9). |
| Pass 3 — Independent recomputation | Pass | Hand-recomputed G-a (exact identity), G-b (all ratios from `make_tables.out`), G-c (both bounds and $\eta E_{\rm eig}\approx -0.920$ at $\eta=10^{-3}$), Table 2 quadrature sum (`22.17` unrounded, `22.12` rounded), and mixed-estimator slope (`1.07` $\approx 1.1$). |
| Pass 4 — Dimensions and units | Pass with findings | Atomic units ($D=1/2$) are consistent across displayed equations in all three documents; in G-c, $C$ carries dimensions of $\text{bohr}^{-3}$ ($\propto \dt^{-3/2}$), left unstated in `article.tex` (D1.9). |
| Pass 5 — Limits and special cases | Pass | Verified Lévy-bridge last interior bead ($m=2$: midpoint, variance $\dt/2$), far-field slice potential ($I(\bx,\bx)/\dt \to -1/r$ exponentially in $r^2/(D\dt)$), and failure of the fixed-$C$ $\eta^3$ lower bound as $\dt\to 0$ at fixed $\eta$ (D1.9). |
| Pass 6a — Code against description | Partial (1 MINOR, 1 NIT) | Checked every module, function, default, formula, and all 71 test cases; `code-guide.tex` Sec. 5 falsely claims saved `.npz` files store `final_paths` (D1.2); minor omission/mismatch in test table and unused import (D1.11). |
| Pass 6b — Independent computation | Not performed | `code_executed: no`. Verified the Lévy conditional mean/variance, oscillator recurrence, and G-b ratios analytically and by hand arithmetic instead. |
| Pass 7 — Provenance | Partial (3 MINOR) | Web-verified all 10 article citations: 9 confirmed, Shankar `[3]` points to the wrong chapter (ch. 8 instead of ch. 21, §21.2: D1.4). Checked `ai-use.tex` against bundle: contradicts `article.tex` on S01 clean context (D1.3), overstates independence of Claude audit (D1.5), and misstates E17/90%/`QUESTION`/S03 `[FOCUS]` (D1.8). |
| Pass 8 — Consistency | Fail (3 MINOR) | Cross-checked all shared numbers across the three PDFs, `README.md`, and outputs: quadrature accuracy contradicts itself across Sec. 4, Table 2, Table 3, and C1.2 (D1.1); `1.672(4)` misattributed to "the same $\dt$" after $\dt=1/16$ (D1.6); `end ⟨r⟩` omitted from description of 84 comparisons (D1.7). |
| Pass 9 — Overclaiming and completeness | Partial (2 MINOR) | G-b's localised-defect remark is properly qualified; `ai-use.tex` is generally balanced, but both `article.tex` and `ai-use.tex` gloss over the author-compiled/self-reviewed part of `claude-audit-1.md` (D1.5), `article.tex` omits C1.4's under-equilibration of `Cc_prim_eta0.3` (D1.7), and S04's numerical extrapolation of order $3/2$ is stated as an asymptotic fact (D1.9). |
| Pass 10 — Presentation | Partial (2 NIT) | Page limits, headers, two-column layout, and house style (no `\emph`, plain prose) pass; Table 3 is never referenced in the text and Figs. 1–3 are referenced out of numerical order (D1.10); minor typos/notation nits collapsed in D1.11. |

#### FOCUS table

| Item | What was done and what was found |
|---|---|
| G-a | Derived $K_0(r,r')$ from $r(\mathcal{T}\chi)(r)$ with $\chi=u/r$, expanded $|\bx-\bx'|^2=(r-r')^2+2rr'(1-\mu)$, substituted $v=rr'(1-\mu)/(2D\dt)$, and verified the prefactor $2\pi rr'\cdot(4\pi D\dt)^{-3/2}\cdot(2D\dt/(rr'))=(4\pi D\dt)^{-1/2}$ and limits $[0, rr'/(D\dt)]$. Both forms are algebraically identical; matches `transfer.py` and recovers the image-method free kernel at $I=0$. |
| G-b | Recomputed all ratios by hand from `make_tables.out` Tables 2–4: at $\dt=1/2$, $1s/2s=8.467$ (`8.47`), $3s/2s=0.2939$ (`0.294`); at $\dt=1/32$, $1s/2s=8.141$ (`8.14`), $3s/2s=0.2954$ (`0.295`), $(E_{2s}-E_{2p})/(E_{2p}-E_2)=73.17$ (`73`); at $\dt=2^{-8}$, $1s/2s=8.048$ (`8.05`); $|\psi_{ns}(0)|^2\propto n^{-3}$ gives $8:1:8/27\approx 0.296$. The localised-defect sentence is **plausible and consistent with scaling, and properly qualified as unproven** ("its coefficient is not derived here"); however, calling $3/2$ and $2$ "asymptotic orders (S04)" omits that S04 only extrapolated them numerically (D1.9). |
| G-c | Proved $\lambda_0 \le \|e^{-\dt V_\eta/2}\|^2 \|e^{-\dt K}\| = e^{\dt/\eta}$ and, with trial state $\phi=\mathbf{1}_{B_\eta}/\sqrt{|B_\eta|}$, $\lambda_0 \ge \frac{4\pi}{3}(2\pi\dt)^{-3/2} e^{-2\eta^2/\dt} e^{\dt/\eta}\eta^3$, giving $C=C(\dt)\sim \frac{\sqrt{2}}{3\sqrt{\pi}}\dt^{-3/2}$ ($\text{bohr}^{-3}$) for small $\eta\lesssim\sqrt{\dt}$. At $\dt=1/4, \eta=10^{-3}$, the bound yields $\eta E_{\rm eig}\le -0.920$, matching `predict_all.out` (`-0.9202`, printed `-0.92`). Domain and $\dt$-dependence of $C$ are omitted in the text (D1.9). |
| G-d | (i) F1.1 numbers (`17.6`, `0.57`, `0.51`, `87`, `3×10⁻⁶`, `0.023`, `3.1`, `8--10`, `0.45`, `0.91`, `0.33`, `0.24`) all match `check_hist_cov.out`; "measurably not the exact one" still holds via exact null ($3\times 10^{-6}$), Hotelling ($0.023$), and $\langle r\rangle_{\rm mid}$ ($5\sigma$). (ii) F1.2 mixed energies (`-0.4646`, `-0.5009`) match `check_primitive_EL.out`. (iii) C1.1 calibration (`90%`, `±8×10⁻⁴`, `1.2σ`) matches `g_stats.out` §4. (iv) C1.3 Table II limit is fixed properly; **C1.2 was NOT updated in Table 3** (still `< 8×10⁻⁸` and `|δI|<10⁻⁶`), remains inconsistent with C1.2's `"near"` pair error (`5.4×10⁻⁷`) in Sec. 4, and conflicts with Table 2's `< 0.01` ($\times 10^{-4}$) vs Sec. 4's `3.2×10⁻⁶` (D1.1). |
| G-e | Verified counts: 43 claims (`c1`–`c43`), 15 chunks (`K1`–`K14`, `K1b`), `pc1`–`pc4`, 84 comparisons, 19 runs, 71 tests, ~1.5 days (`PLAN.md`/`protocol.md` Nov 26–27), and all 6 rows of the verdict table against `/index.yaml` and the audit reports. Found contradiction with `article.tex` on S01 clean context (D1.3), overstated Claude-audit independence (D1.5), and minor inaccuracies on E17/90% conditioning/`QUESTION`/S03 `[FOCUS]` (D1.8). Balance is otherwise candid and fair. |
| G-f | Checked every module, function/class name, `RunConfig` defaults/example, sweep (`max(1, 2*M//seg)` + 4 end moves), seed `100003*S+c`, Lévy-bridge derivation, $t=\sin^2(\varphi/2)$ Jacobian, grading threshold (`0.4`), oscillator recurrence, and manual count of pytest cases (70 fast + 1 slow = 71). Found false claim that saved runs store `final_paths` (D1.2) and minor nits (D1.11). Run times, `regression_original.json` size (5), `seed=1002` in `run_all.py`, and scripts other than `make_spectrum_figure.py` cannot be verified from the bundle. |
| G-g | `article.pdf`: 6 pages excluding references (refs `[4]`–`[10]` on p. 7), two columns, course headers; `ai-use.pdf`: 1 page; `code-guide.pdf`: 4 pages; no `\emph`, plain prose. **Table 3 is never referenced in `article.tex`**, Fig. 1 is placed on p. 1 but first cited in Sec. 5, and Fig. 3 is cited before Fig. 2 in Sec. 3 (D1.10). |
| G-h | Cross-checked all shared numbers across the three documents, `README.md`, and raw outputs. Agreed: `71` (`70`+`1`) tests, `84` comparisons, `19` runs, `-0.5010(22)`, `24%` blocking, `0.4√(DΔτ)`, histogram p-values (`0.57`, `3×10⁻⁶`), `5×10⁻⁴` failed quadrature, `4` Table I entries. Disagreed: quadrature accuracy in Table 3/Table 2/Sec. 4 (D1.1), S01 clean context (D1.3), Claude-audit provenance in `README.md` (D1.5), and `90%` conditioning in `ai-use.tex` (D1.8). |

#### Independent analytical recomputations and checks (Passes 3, 5, 7)

- **G-a (Radial kernel, `[D]`):** For spherical $\chi(r)=u(r)/r$,
  $$r(\mathcal{T}\chi)(r) = r\int_0^\infty dr'\, r'^2 \frac{u(r')}{r'} \cdot 2\pi \int_{-1}^1 w(\bx,\bx')\,d\mu = \int_0^\infty K_0(r,r') u(r')\,dr', \quad K_0(r,r') = 2\pi r r' \int_{-1}^1 w(\bx,\bx')\,d\mu.$$
  With $w=\rho_0 e^{-I}$, $\rho_0=(4\pi D\dt)^{-3/2}\exp\!\big(-[(r-r')^2+2rr'(1-\mu)]/(4D\dt)\big)$, and $v = rr'(1-\mu)/(2D\dt)$, we have $d\mu = -(2D\dt/(rr'))\,dv$, $v(\mu=1)=0$, $v(\mu=-1)=rr'/(D\dt)$, and
  $$K_0(r,r') = 2\pi r r' \cdot (4\pi D\dt)^{-3/2} \cdot \frac{2D\dt}{rr'}\, e^{-(r-r')^2/(4D\dt)} \int_0^{rr'/(D\dt)} dv\, e^{-v} e^{-I} = \frac{e^{-(r-r')^2/(4D\dt)}}{\sqrt{4\pi D\dt}} \int_0^{rr'/(D\dt)} dv\, e^{-v} e^{-I}.$$
  Exact match with `article.tex` Sec. 4 and `code-guide.tex` eq. (5).
- **G-b (S04 ratios from `make_tables.out`, `[D]`):**
  - $\dt=1/2$: $2.125373\times 10^{-2} / 2.510220\times 10^{-3} = 8.4669$ (`8.47`); $7.377936\times 10^{-4} / 2.510220\times 10^{-3} = 0.2939$ (`0.294`).
  - $\dt=1/32$: $8.361136\times 10^{-4} / 1.027055\times 10^{-4} = 8.1409$ (`8.14`); $3.034214\times 10^{-5} / 1.027055\times 10^{-4} = 0.2954$ (`0.295`); $(1.027055\times 10^{-4} - 1.384775\times 10^{-6}) / 1.384775\times 10^{-6} = 73.17$ (`73`).
  - $\dt=2^{-8}$: $4.930640\times 10^{-5} / 6.126315\times 10^{-6} = 8.0483$ (`8.05`).
  - Scaling check: the Jensen kernel defect $\frac{1}{2}\operatorname{Var}(\int_0^{\dt} |Y_u|^{-1}du)$ behaves as $O(\dt)$ inside $r\lesssim\sqrt{\dt}$ (volume $\sim \dt^{3/2}$) and as $\frac{D\dt^3}{12 r^4}$ outside, so integrating against $|\psi_{ns}(r)|^2$ and dividing by $\dt$ gives $\Delta E_{ns} \propto |\psi_{ns}(0)|^2 \dt^{3/2} \propto n^{-3}\dt^{3/2}$.
- **G-c (Primitive bounds, `[D]`):** For $T_\eta = e^{-\dt V_\eta/2} e^{-\dt K} e^{-\dt V_\eta/2}$ with $V_\eta(r)=-1/\max(r,\eta)$, $\|e^{-\dt V_\eta/2}\| = e^{\dt/(2\eta)}$ and $\|e^{-\dt K}\|=1$, so $\lambda_0 \le \|T_\eta\| \le e^{\dt/\eta}$. For $\phi = |B_\eta|^{-1/2}\mathbf{1}_{B_\eta}$ ($s$-wave, $|B_\eta|=\frac{4\pi}{3}\eta^3$), $|\bx-\bx'|\le 2\eta$ on $B_\eta\times B_\eta$, giving $\lambda_0 \ge \langle\phi|T_\eta|\phi\rangle \ge \frac{4\pi}{3}\eta^3 (2\pi\dt)^{-3/2} e^{-2\eta^2/\dt} e^{\dt/\eta}$. At $\dt=1/4, \eta=10^{-3}$, $C = \frac{8\sqrt{2}}{3\sqrt{\pi}}\approx 2.128\ \text{bohr}^{-3}$ gives $-\frac{\eta}{\dt}\ln(C\eta^3) \approx +0.080$, so $\eta E_{\rm eig} \le -0.920$ (matching `predict_all.out`: `-0.9202`).
- **Pass 3 (Budget and mixed-estimator slope, `[D]`):** Unrounded budget $\sqrt{4.78^2+14.53^2+0.23^2+16.04^2+0.01^2} = \sqrt{491.30} = 22.17 \to 22.2$ ($\times 10^{-4}$); rounded entries give $\sqrt{4.8^2+14.5^2+0.2^2+16.0^2} = \sqrt{489.33} = 22.12 \to 22.1$. Noise-free `E1` slope between $\dt=1/2$ and $1/32$ from `predict_all.out`: $\log_2(0.00431886/0.00022452)/4 = 4.266/4 = 1.07 \approx 1.1$.
- **Pass 5 (Unstated limits, `[D]`):** (1) Lévy bridge at last interior bead ($i=s-1 \implies m=2$): mean $(\mathbf{y}_{s-2}+B)/2$, variance $\dt/2$. (2) Far-field slice potential ($r\gg\sqrt{D\dt}$, $\bx=\bx'$): $z=r/(\sqrt{D\dt}\sin\varphi)\gg 1 \implies h(z)\approx \sqrt{D\dt}\sin\varphi/r$, so $I(\bx,\bx)/\dt \to -\frac{1}{2r}\int_0^\pi \sin\varphi\,d\varphi = -1/r$, with exponentially small $O(e^{-r^2/(D\dt)})$ corrections. (3) Primitive lower bound as $\dt\to 0$ at fixed $\eta$: $e^{-2\eta^2/\dt}\to 0$, so the $\eta^3$ lower bound with fixed $C$ does not hold uniformly as $\dt\to 0$.
- **Pass 7 (Web verification of article citations, `[V]` `{ver: tool}`):** Confirmed bibliographic details and content for `[1]` Kole & De Raedt, Phys. Rev. E **64**, 016704 (2001); `[2]` Feynman & Hibbs (1965); `[4]` Simon, Bull. Amer. Math. Soc. **7**, 447 (1982); `[5]` Reed & Simon Vol. I (1980), Thm. VIII.31; `[6]` Kato, Adv. Math. Suppl. Stud. **3**, 185 (1978); `[7]` Takahashi & Imada, J. Phys. Soc. Jpn. **53**, 3765 (1984); `[8]` Sarsa, Schmidt & Magro, J. Chem. Phys. **113**, 1366 (2000); `[9]` Flyvbjerg & Petersen, J. Chem. Phys. **91**, 461 (1989); `[10]` Duru & Kleinert, Phys. Lett. B **84**, 185 (1979). Found wrong chapter locator in `[3]` Shankar (2nd ed., 1994): imaginary-time formalism is in Ch. 21, §21.2, not Ch. 8 (D1.4).

#### Findings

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

#### Frozen

- `article/article.tex` Sec. 2 (primitive divergence proof, Kato-class and product-formula argument) and Sec. 3 up to the $s$-level ratios (Kole–De Raedt slice weight, uniform bound $\sqrt{2\pi\dt}$, normalisability of $A_M$, non-normalisability of the closed-path trace, and the numerical S04 ratios `8.47:1:0.294`, `8.14:1:0.295`, `8.05`, and `73`).
- `article/article.tex` Sec. 4 radial kernel formula $K_0(r,r')$, Sec. 5 F1.1 histogram covariance numbers (`17.6`, `0.57`/`0.51`, `87`, `3×10⁻⁶`/`0.023`, `3.1`, `8--10`), F1.2 cut-Hamiltonian mixed energies (`-0.4646`, `-0.5009`), C1.1 budget calibration (`90%`, `±8×10⁻⁴`, `1.2σ`), Table 1, and Sec. 6 Table II limit wording and bias numbers (`1.5×10⁻³`, `3.5×10⁻³`, `6.2×10⁻⁴`, `1.4×10⁻³`).
- `article/ai-use.tex` verdict table (all 6 rows match `/index.yaml` and the two audit reports), claim/chunk counts (`43`, `15`), `84` comparisons, `19` runs, `71` tests, and timeline ("about a day and a half").
- `montecarlo/docs/code-guide.tex` Secs. 1–4 and 6–7 mathematical derivations ($t=\sin^2(\varphi/2)$ substitution and Jacobian, Lévy-bridge mean and variance, detailed-balance argument, radial kernel eq. (5), oscillator and free-particle recurrences, seed formula `100003 S + c`, sweep structure, and test count `70`/`71`).

#### Confidence in this audit

- **High confidence:** All nine `MINOR` findings and both `NIT` findings are directly verified against exact lines in the attached bundle or tool-verified web sources (Shankar 2nd ed. TOC/preface).
- **Least sure / not checked (outside the bundle or `code_executed: no`):**
  - No Python code was executed (`code_executed: no`, so Pass 6b was not performed); pytest execution (`70`/`71` passing), `tests/test_report.txt`, and `pytest.ini` were not observed directly.
  - The following files/claims referenced in the deliverables are not in the bundle and could not be settled: `tests/fixtures/regression_original.json` (assumed 5 cases from docstring), `code/run_all.py` (`seed=1002` for `E1_a0.8_dt0.125`), `montecarlo/scripts/` other than `make_spectrum_figure.py` (including claimed run times of `20 s`, `40 s`, `1.5 h`), `paper/kole-deraedt-2001/` directory listing ("four files" and `pi-checks/`), `S01`–`S04` `meta.yaml` / audit prompts (whether S03's `[FOCUS]` block went out empty), and `check_transfer.out` / `radial_solver.out` (precision claims `4×10⁻¹¹`, `3×10⁻¹³`, `5×10⁻¹²`, `1.4×10⁻¹¹`, `2×10⁻¹²`; `test_reference_solutions.py` checks only `1e-9`, `1e-8`, `1e-6`).
  - Raw `.npz` files and `a_slice_action.out` were not in the bundle, so `analyze.out`, `check_hist_cov.out`, and `claude-audit-1.md` C1.2's `"near"` pair error (`5.4×10⁻⁷`) were taken from the attached outputs/reports.
