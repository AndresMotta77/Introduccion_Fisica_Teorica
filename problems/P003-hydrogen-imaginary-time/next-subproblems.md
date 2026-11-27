# P003 — proposed subproblems for the audit loop (2026-11-27)

Proposed by Claude (PI) after the results audit `audit/claude-audit-1.md`. Each one is written so
that its prompt0 can hold only the subproblem, with no project context (the rule of 2026-10-19).
Numbering follows PLAN §6 where a slot exists (S05, S06, S13, S14); new slots start at S15.
Status (2026-11-27, afternoon): S05 and S15 drafted as prompt0s, folders laid out, not yet sent;
the rest are proposals only. The S05 [FOCUS] block is under K9 in `paper/kole-deraedt-2001/chunks.md`;
the S15 block is below, since S15 is not a paper chunk.

| id | title | strengthens | size | when |
|---|---|---|---|---|
| S05 | Normalisability of the projected weight and finite variance of its estimators | the article's only proof never run through the loop; the error bars | full, 1–2 rounds | today |
| S15 | A calibrated error budget for an extrapolated Monte Carlo estimate | audit C1.1 (budget covers 0.90, not 0.68) | standard, 1 round | today |
| S06 | Time-step dependence of the mixed energy estimator | the extrapolation, the largest budget entry | full, 2 rounds | after Friday |
| S16 | The Δτ^{3/2} term of the s-state levels | S04's open item; Sec. 6 | full, 2 rounds | after Friday |
| S14 | Extension: the Duru–Kleinert path integral | the guide's phase 4 | full, 2–3 rounds | after Friday |
| S13 | What Kole and De Raedt's Table II measured | Sec. 6, audit C1.3 | standard, 1–2 rounds | after Friday |

---

## S05 — Normalisability of the projected weight and finite variance of its estimators (chunk K9)

Question. With w(x, y) = ρ₀(x, y; Δτ) exp(−∫₀^Δτ du E[V(Y_u)]) (Brownian-bridge average,
V = −1/r, D = ½) and Ψ_T = e^{−αr}:
(a) prove that A_M = ∫ Ψ_T(x₀) ∏ w(x_k, x_{k+1}) Ψ_T(x_M) is finite and positive for every M ≥ 1;
(b) prove that the closed-path integral ∫ ∏ w over R^{3m} (periodic) is infinite;
(c) prove that E_L = −α²/2 + (α − 1)/r, r, 1/r and r² have finite second moments under the
    end-bead and middle-bead marginals (what the central limit theorem behind the error bars needs);
(d) prove that with the primitive weight e^{−Δτ(V(x)+V(y))/2} the projected integral is infinite for
    any Ψ_T bounded below near the origin.
Complete answer: four proofs with every inequality written out.
Drafted 2026-11-27 with a narrower scope (see `S05-projected-weight-normalisability/meta.yaml`):
(a), (b) with an exponential and a Gaussian trial function, and (c); (d) left to S01.
Perturbation test: V = −1/r^γ. For which γ does each of (a)–(d) survive? (The bridge average stays
bounded for γ < 2; Gaussian smearing in 3D is finite for γ < 3.)
Why now: the article's normalisability argument (Sec. 3) was written by the PI and only
self-checked; (c) is assumed by every error bar and proved nowhere.

## S15 — A calibrated error budget for an extrapolated Monte Carlo estimate

Question. Given five estimates E(Δτ_i) ± σ_i (Gaussian, independent) of a quantity whose Δτ
dependence is smooth with unknown form, and two such data sets for different trial functions
that must share the limit E(0), design an extrapolation and uncertainty rule whose 68% interval
has 68% frequentist coverage. Show the coverage by simulation over a stated class of smooth
curves, show which entries of a "fit spread + drop-largest + trial difference" budget
double-count statistical noise, and apply the rule to the data supplied.
Complete answer: the rule, a coverage table, the applied result with its interval.
Perturbation test: a curve class with a Δτ^{1/2} term (where low-order fits are biased): the rule
must report a wider interval, not a biased one.
Why now: audit C1.1 found the pre-registered budget covers 0.90 in toys. The outcome can go into
the article as a disclosed post-hoc analysis beside the pre-registered number.

Drafted 2026-11-27 as `S15-calibrated-error-budget/prompts/prompt0.md`. The data are the E1 and
E2 values of E_mix, blinded by an additive constant recorded only in that folder's `meta.yaml`.
The solver sees R0 restated without the physics.

[FOCUS] for round 1 of S15, to paste into the audit prompt once answer-1 exists:

```
[FOCUS]
1. (a). The PI's run of R0 on the blinded data: set A, M1 Q0 = -0.302720 +- 3.07e-4, chi2 3.46/3,
   drop -4.31e-4, rejected (drop larger than its error); M2 Q0 = -0.303388 +- 4.78e-4,
   chi2 0.13/2, drop -1.6e-5, accepted; M3 Q0 = -0.304840 +- 2.32e-3, p = 0.48 +- 0.27,
   chi2 0.26/2, drop +1.0e-3, accepted. Set B (M2) Q0 = -0.301784 +- 9.7e-4. Central M2;
   entries: statistical 4.78e-4, extrapolation 1.45e-3, trial 1.60e-3; total 2.22e-3. Rounding
   of the standard errors in the prompt moves these by less than 1e-6. A different result in
   (a) is an error in (a) unless the answer shows R0 is ambiguous at that step.
2. (b). The PI's own toy study (2000 replications, noise-free curves below plus Gaussian noise):
   when M2 is selected, R0's total covers the truth in about 0.90 of cases, not 0.68; the 68%
   half-width of R0's central value is about 7.9e-4. Two entries repeat statistical noise: the
   trial entry |Q0_A - Q0_B| has, when the true difference is zero, a half-normal distribution
   with scale sqrt(se_A^2 + se_B^2) (here the observed value is 1.48 such units), and the spread
   entry is set by the M3 fit, whose free exponent five points barely constrain. Check whether
   the answer finds these, and whether its coverage is computed for the whole rule including the
   acceptance tests and the selection, not for a fixed model.
3. Noise-free values of the two curves at the data points, on the blinded scale, for testing R1
   on the actual curves (the solver does not have them):
   A: h = 1/2, 1/4, 1/8, 1/16, 1/32 -> -0.2980811, -0.3001493, -0.3013128, -0.3019013, -0.3021755
   B: h = 1/2, 1/4, 1/8, 1/16 -> -0.3070331, -0.3048622, -0.3035966, -0.3029396
   True Q(0) = -0.3024, to within 2.3e-5. Run R1 on toys built from these curves and the stated
   standard errors and report its coverage. This tests R1 on one curve that may lie outside the
   solver's class C.
4. Check that R1 is a complete algorithm, that it was fixed before it met the data (or that a
   change afterwards is reported), and that the Monte Carlo error of every coverage figure is
   given.
5. The class C. Check that it contains an h^{3/2} term, that its coefficient ranges cover what
   the data allow (curvature of either sign, set B approaching from below and set A from above),
   and that the coverage claim is not an average dominated by easy curves.
6. Perturbation test (audit pass 8): a class with an h^{1/2} term, for example
   Q_j(h) = Q0 + c_j h^{1/2} + a_j h with c_j chosen so the toy data still pass the chi^2 tests
   at the rate the real data do. Low-order fits are biased there. R1 must report a wider interval
   or flag the problem, not a narrow interval centred on a biased value. Run it.
7. Blinding. The answer must report blinded numbers and must not try to undo the blinding. The
   PI unblinds; the offset is not part of this audit.
```

## S06 — Time-step dependence of the mixed energy estimator (chunk K10, part)

Question. For a positive symmetric slice operator T_Δτ approximating e^{−ΔτH}, with top
eigenvector φ_Δτ, derive the leading behaviour of
E_mix(Δτ) = ⟨HΨ_T, φ_Δτ⟩/⟨Ψ_T, φ_Δτ⟩ − E₀ in terms of the defect T_Δτ − e^{−ΔτH}. Show that it is first
order in the error of φ_Δτ, find its dependence on α for Ψ_T = e^{−αr} (sign change at α = 1), compare
with the oscillator under the bridge-averaged weight (closed form available), and predict the
leading power of Δτ for V = −1/r.
Complete answer: the formula, the oscillator check, the Coulomb exponent, a comparison with
supplied noise-free values of E_mix(Δτ).
Perturbation test: the oscillator (where the answer must come out O(Δτ²)); α ↔ 2 − α.
Why: the extrapolation entry dominates the budget; a derived leading order lets a future
protocol fix the fit model in advance.

## S16 — The Δτ^{3/2} term of the s-state levels

Question. For the bridge-averaged Coulomb slice operator, derive the asymptotic form
E_ns(Δτ) − E_ns = c |ψ_ns(0)|² Δτ^{3/2} + O(Δτ²) with an explicit constant c, from the near-nucleus
defect of the action; explain why states with l ≥ 1 have no Δτ^{3/2} term. Check the predicted
scaling against supplied values of E_1s, E_2s, E_3s(Δτ).
Perturbation test: a soft-core potential −1/√(r² + a²) (no cusp): the Δτ^{3/2} term must vanish.
Why: closes S04's open item, and gives the correct fit model for any eigenvalue-based estimator,
including the comparison with Kole and De Raedt.

## S14 — Extension: the Duru–Kleinert path integral

Question. Derive the hydrogen spectrum from the path integral via the Kustaanheimo–Stiefel
transformation and a time reparametrisation to a four-dimensional oscillator. State where the
Coulomb singularity goes, and what the reparametrisation does to the time slicing.
Perturbation test: two dimensions (Levi-Civita map to a 2D oscillator), where the spectrum is
−1/(2(n − ½)²), not −1/(2n²): a recited 3D derivation will not track the change.
Why: the guide's phase-4 extension; recitation risk is high, so the perturbation test matters.

## S13 — What Kole and De Raedt's Table II measured (chunk K11)

Question. The closed-path approximant of the paper is not normalisable for hydrogen. Determine
what a finite simulation of it computes (box, implicit cutoff, or localisation of the walkers),
which estimator reproduces the reported numbers, and the τ dependence of that estimator.
Why: Sec. 6 compares with Table II without knowing the estimator; audit C1.3 corrected the
statement of the limit.
