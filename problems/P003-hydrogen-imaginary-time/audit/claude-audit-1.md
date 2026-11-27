# P003 results audit by Claude — round 1 (independent of the Gemini audit)

```
auditor_model:   claude-opus-5-5 (two roles, see below)
model_source:    self-reported
effort:          unknown
tools:           code execution: yes; web: no
code_executed:   yes
date:            2026-11-27
```

## How this audit was done, and how independent it is

Two sources, marked throughout:

- **[A]**: a fresh agent with no access to the conversation in which the work was produced. It got
  the files and the brief `audit-prompt-results-1.md`, and wrote and ran its own scripts. It was
  stopped twice (a usage limit, then a user stop) before writing a report. Its scripts and outputs
  are in `audit/claude-audit-1/`. Two of its scripts (`g_stats.py`, `g3_cc_warmup.py`) were
  written by it but run afterwards by the author, unchanged.
- **[S]**: self-review by the author (Claude, in the session that wrote the code and the article).
  That is weaker evidence: the author checks with the beliefs that produced the work. One
  author-added script: `e2_caseH_reseed.py`, the agent's test repeated with a new seed.

Not covered at all: provenance of the citations (pass 7, beyond the two checked on 2026-11-26),
and a line-by-line read of `analyze.py`'s LaTeX-macro code.

## Verdict

**ACCEPT-WITH-FIXES.** The sampled distribution, the slice action and the predictions all hold
up under independent recomputation. The headline uncertainty is miscalibrated: the pre-registered
budget covers the truth in about 90% of toy replications, not 68%. Two statements in the article are
inaccurate (slice-action accuracy, the Table II limit). None of this changes a conclusion.

## Pass table

| pass | outcome | one line |
|---|---|---|
| 1 fidelity | pass | guide deliverables present; deviations disclosed in protocol addenda [S] |
| 2 structure | pass | Secs. 2–3 arguments complete at article level [S] |
| 3 recomputation | pass | slice action, end/middle-bead marginals and E_mix recomputed independently [A] |
| 4 dimensions | pass | bound √(πΔτ/D) = √(2πΔτ), free-step variance Δτ, ρ₀ normalisation [S][A] |
| 5 limits | pass | α = 0.6 and Δτ = 1/3 runs agree with predictions; nucleus closed form reproduced [A] |
| 6 code | pass with findings | moves exact on Gaussian and small hydrogen cases; quadrature claim too strong (C1.2) [A] |
| 7 provenance | not performed | — |
| 8 bias | partial | budget miscalibrated (C1.1); one residual trend (C1.5) [A] |
| 9 overclaiming | minor | Table II limit worded wrongly (C1.3) [S] |
| 10 presentation | minor | numbers come from generated macros; rounding of the budget total off by 0.1 (C1.6) [A] |

## FOCUS table

| item | what was done | result |
|---|---|---|
| F-a detailed balance | exact Gaussian path covariance for the oscillator (M = 2–6, five segment lengths, 30 000 chains each); exact marginals for hydrogen M = 4, Δτ = 1/2, α = 0.6, all beads [A] | every z within ±1.6; KS p = 0.28, 0.012, 0.14, repeated with a new seed: 0.32, 0.30, 0.30 [A][S] |
| F-b shared formula | simulated Brownian bridges (no Gaussian-marginal formula) for five pairs, including both beads on the nucleus [A] | agreement within 1.5σ; −√(2πΔτ) reproduced at the nucleus [A] |
| F-c normalisability | each inequality checked; closed-path argument w ≥ ρ₀ (I < 0) [S]; bound −I ≤ √(2πΔτ) over 2000 random pairs, equality at the origin to 1e−12 [A] | holds |
| F-d mixed estimator | auditor's own predictor (own discretisation) for eight runs [A] | E_mix agrees to < 1e−6, r_mid to 1e−5 |
| F-e perturbation | α = 0.6, Δτ = 1/8, T = 12; α = 0.8, Δτ = 1/3, T = 8 [A] | all |z| < 1.5 |
| F-f post-hoc | read protocol addenda against the article [S] | disclosed; legitimate as labelled; see C1.1 for the budget |
| F-g budget | toy replications of the whole pipeline; blocking of middle-bead observables; warm-up drift [A] | C1.1, C1.4 |
| F-h bias list | below | — |
| F-i Table II | the limit as worded is wrong [S] | C1.3 |

## Findings

**C1.1 — MAJOR — the quoted uncertainty of E_1s is not a 68% interval.**
Location: article Table 2 and Eq. (8); `code/analyze.py` budget; protocol Addendum 1.
Claim: E_1s = −0.5010(22) with a budget whose entries are combined in quadrature.
Evidence [A] (`g_stats.py`, `g_stats.out` §4): 2000 toy replications (noise-free predictions plus
Gaussian noise with the reported errors) pushed through the same fits and rules. When the central
model is p = 1,2, as in the real data, the quoted total covers the truth in 0.90 of cases (nominal
0.68). The 68% half-width of the pipeline's E₀ is about 7.9×10⁻⁴; the stat entry alone covers 0.32.
Two entries double-count statistics: the trial-function entry (E1 − E2 = −1.60×10⁻³) is 1.48σ of pure
statistical noise, and the extrapolation entry is set by the free-exponent fit (±2.3×10⁻³), which
five points barely constrain.
Consequence: the error bar is conservative by about a factor 2.8, and "the 10⁻³ target is not met"
depends on that. With a calibrated 68% interval of about ±8×10⁻⁴, E_1s = −0.5010 is 1.2σ from −½.
Test: the toy study itself; rerun it for any revised rule. fix_supplied: no. A legitimate remedy is
to keep the pre-registered number and add the toy calibration as a disclosed post-hoc analysis.

**C1.2 — MINOR — the slice-action accuracy stated in the article is too strong.**
Location: article Sec. 4 ("below 8×10⁻⁸ on typical pairs and 2×10⁻⁸ near the nucleus").
Evidence [A] (`a3_threshold_scan.out`, `a_slice_action.out`): for a bead just above the grading
threshold (ρ = |x|/√(DΔτ) = 0.41) the error reaches 1.8×10⁻⁶ at Δτ = 1/2 and 6.5×10⁻⁷ at Δτ = 1/8;
"near" pairs reach 5.4×10⁻⁷. The tests in `montecarlo/tests/test_slice_action.py` (tolerance 1e−6)
never place a bead at ρ ≈ 0.41.
Effect: negligible for the energy (a shell of beads, δI ≤ 2×10⁻⁶ per affected slice).
Test: add ρ ∈ [0.40, 0.45] to the slice-action tests. fix_supplied: no.

**C1.3 — MINOR — the Table II limit is worded wrongly.**
Location: article Sec. 6; protocol §9 ("−d ln λ₀/dτ, the β → ∞ limit of −∂ ln Ẑ_m/∂β at fixed m").
Evidence [S]: at fixed m, β → ∞ sends τ = β/m → ∞. What holds: with the derivative taken at fixed m,
−∂ ln Ẑ_m/∂β = −(1/m) ∂_τ ln Tr T_τ^m, which tends to −d ln λ₀/dτ as m → ∞ at fixed τ (ground-state
dominance). For hydrogen Ẑ_m itself is infinite (Sec. 3), so the statement applies to the
s-wave operator, which is what was computed. The numbers are unaffected.
fix_supplied: yes (the corrected statement above).

**C1.4 — MINOR — the short control runs are too short for middle-bead moments.**
Location: results for C-c at η = 0.3 (500 warm-up, 2000 measured sweeps, 32 chains).
Evidence [A] (`g_stats.out` §1, `g3_cc_warmup.out`): warm-up drift z = −3.4 for r_mid; z stays at
−1.6 to −2.7 after discarding up to 1000 sweeps. Integrated autocorrelation times of middle-bead
observables are 20–70 sweeps in the production runs (warm-up 1000 sweeps is 15–50 of them, adequate)
and their blocking ratios are 0.8–1.24 (errors credible). The control criterion used only E_mix,
which passes. Test: rerun C-c with production length if its middle-bead moments are quoted.

**C1.5 — QUESTION — a 2σ trend in the E1 residuals.**
Evidence [A] (`g_stats.out` §3): residuals (MC − prediction)/σ for E1 are +1.26, +1.89, +0.35,
−0.36, −1.44 (χ² = 7.5/5, acceptable), but a linear trend in Δτ is +2.0σ, and the central E₀ lies
1.86σ below the same fit applied to the noise-free predictions. E2 shows no trend (χ² = 1.6/4). Most
likely a fluctuation (the repeat at Δτ = 1/2 gave z = +0.53). Test: more statistics at Δτ = 1/32
(about 25 min on two cores).

**C1.6 — NIT — budget total rounding.** √(4.8² + 14.5² + 0.2² + 16.0²) = 22.1, the table prints
22.2 (computed from unrounded entries; consistent, but a reader recomputing will get 22.1) [A].

## Bias list (F-h)

| mechanism | symptom | covered by | result |
|---|---|---|---|
| error in E[1/\|Y\|] shared by sampler and predictor | both agree, both wrong | bridge simulation [A]; montecarlo test_bridge_average | none found |
| broken detailed balance | moments off at finite Δτ | exact Gaussian covariance, hydrogen M = 4 marginals [A] | none found |
| prediction grid error | sampler matches a wrong reference | auditor's own predictor [A] | agree to 1e−5 |
| insufficient projection | T-dependence | deterministic T scan; P runs | 2×10⁻⁵ at T = 16 |
| warm-up bias | drift between early and late blocks | drift z, discard tests [A] | production fine; short control C1.4 |
| underestimated errors (autocorrelation) | blocking ratio > 1 | blocking of all observables [A] | 0.8–1.24 |
| extrapolation model | E₀ shifts with model | fits on noise-free predictions | model bias ≤ 1.6×10⁻⁴ |
| miscalibrated budget | coverage ≠ 0.68 | toy replications [A] | C1.1 |
| quadrature of I | small Δτ-dependent bias | threshold scan [A] | ≤ 2×10⁻⁶ per slice, negligible |
| trial-function dependence | E1 ≠ E2 limits | E2 sweep | 1.5σ, consistent |
| mixed reported as pure | ⟨r⟩ ≈ 1.67 | Fig. 4 | handled |
| selective reporting | missing runs | run log, *.run1.out, addenda [S] | none found |

## Frozen (verified; do not rewrite)

- The slice action, including −√(2πΔτ) at the nucleus and the bound [A].
- The staging and end moves (detailed balance) [A].
- The deterministic predictions of E_mix and the middle-bead moments [A].
- The normalisability bound and the closed-path argument w ≥ ρ₀ [S][A].
- The montecarlo package's regression claim (59 tests pass in the auditor's copy) [A].

## Confidence

Least sure: C1.5 (trend or fluctuation). Not checked: citations; the LaTeX-macro generation line by
line; S04's kernel derivation itself (only its output, by an independent predictor).
