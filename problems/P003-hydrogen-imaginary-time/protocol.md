# P003 protocol: the hydrogen ground state from a projected Kole–De Raedt path integral

Written 2026-11-26, about 17:40 (Bogotá), by Claude (`claude-opus-5-5`, effort `unknown`) as principal
investigator, before the production runs. The user moved the deadline to 2026-11-27 and decided
(same day) that the code, the runs and the article draft are done by Claude in the project
session, with one Gemini audit of code and results standing in for the guide's phase-3 bias
review. This file replaces step 1.7 of `PLAN.md`, which asked for the protocol to be written by
the team.

What was known before this file was written. S01–S04 (closed). Pilot runs of the sampler at
dtau = 1/4, 1/16 (tuning of the segment length, `code/_tune.py`), and the deterministic
predictions of `code/transfer.py` for dtau = 1/2, 1/8, 1/32 at T = 4–32 (`code/_proj.py`). The fit
models below were chosen after seeing those deterministic predictions; that is recorded here so
it is not mistaken for a blind choice.

## 1. Objects and units

Atomic units, infinitely heavy nucleus: H = −½∇² − 1/r, exact E_1s = −½ hartree, ⟨r⟩ = 3/2,
⟨1/r⟩ = 1, ⟨r²⟩ = 3, radial probability P(r) = 4r²e^{−2r}. D = ½.

Sampled object: the ground-state projection with trial-function ends,

A_M = ∫ d³x_0 … d³x_M Ψ_T(x_0) ∏_{k<M} w(x_k, x_{k+1}; Δτ) Ψ_T(x_M),  T = MΔτ,

with the Kole–De Raedt slice weight w = ρ_0 e^{−I}, I = ∫_0^Δτ du ⟨V⟩_u (S02, S04), and
Ψ_T = e^{−αr}. Not the trace: Tr e^{−βH} is infinite for hydrogen (S01), and so is the paper's
closed-path approximant (errata E14).

## 2. Finiteness and normalisability (the statement S05 was to prove)

S04 proved 0 < w(x, x′) ≤ ρ_0(x, x′; Δτ) e^{√(2πΔτ)} for all x, x′ (uniform bound on
−I ≤ q²√(πΔτ/D)). Hence

0 < A_M ≤ e^{M√(2πΔτ)} ∫∫ Ψ_T(x_0) ρ_0(x_0, x_M; T) Ψ_T(x_M) ≤ e^{M√(2πΔτ)} (2πT)^{−3/2} ‖Ψ_T‖_1² < ∞,

using the composition law of ρ_0 and ‖Ψ_T‖_1 = 8π/α³. The integrand is positive and integrable, so
Ψ_T ∏ w Ψ_T / A_M is a probability density on R^{3(M+1)}. The bound is crude (exponential in M),
but only finiteness is needed. With the primitive weight the same integral is infinite for every
M ≥ 1 (S01). Written by Claude; not run through the loop; to be checked by the auditor.

## 3. Estimators

- Energy, mixed: E_mix = ⟨E_L(x_0) + E_L(x_M)⟩/2, E_L = −α²/2 + (α − 1)/r. Converges to E_1s as
  T → ∞ and Δτ → 0. At finite Δτ its limit depends on Ψ_T and is not variational.
- ⟨r⟩, ⟨1/r⟩, ⟨r²⟩ and the histogram of r at the middle bead x_{M/2}: pure estimators
  (distribution ∝ (T^{M/2}Ψ_T)² → φ_0^{Δτ}(x)²). Histogram bins of 0.25 bohr on [0, 10] plus an
  overflow bin, as counts of |x_{M/2}|, so it estimates the radial probability ∫_bin 4πr²φ² dr
  directly (the measure 4πr² dr is in the counts, not added afterwards).
- The end-bead ⟨r⟩ is recorded as the mixed estimator and is not reported as ⟨r⟩.
- Virial energy from the pure ⟨1/r⟩: E_vir = −⟨1/r⟩_mid/2 (a cross-check only).
- Errors: chains are independent; the error of a mean is the standard deviation of the chain
  means divided by √n_chains. The blocking curve of the pooled block series is printed for each
  run to show it has reached its plateau.

## 4. Reference values

- Exact: above. Independent radial solver (`code/radial_solver.py`: finite differences with
  Richardson extrapolation) must give E_1s to 1e−8 and ⟨r⟩ to 1e−6.
- Deterministic predictions at each (Δτ, T, α) from `code/transfer.py` (S04's audited radial
  kernel, Nyström on a radial grid): E_mix(T), the middle-bead moments and bin probabilities,
  and E_eig = −ln λ_0/Δτ. These are the exact expectation values of the sampler, so the Monte
  Carlo can be tested at finite Δτ, not only in the limit.

## 5. Runs (pre-registered)

Segment time 1.0 for energy runs, 4.0 for radial runs (pilot); 16 Gauss–Legendre nodes per panel
in the slice action (`check_slice_weight.py`). Seeds fixed in `code/run_all.py`.

| set | Δτ | T | α | chains × measured sweeps | purpose |
|---|---|---|---|---|---|
| C-a | 1/2, 1/8 | 8 | oscillator, a = 0.7 | 32 × 4000 | positive control vs S03 closed form |
| C-b | 1/8 | 8 | α = 1 | 16 × 500 | exact trial function |
| C-c | 1/4 | 8 | primitive, η = 0.3, 0.1 | 32 × 2000 | negative control vs deterministic primitive |
| E1 | 1/2, 1/4, 1/8, 1/16, 1/32 | 16 | 0.8 | 64 × 15000 | main energy sweep |
| E2 | 1/2, 1/4, 1/8, 1/16 | 16 | 1.2 | 64 × 15000 | trial-function dependence |
| P | 1/8 | 8, 32 | 0.8 | 64 × 15000 | projection length |
| R | 1/4, 1/8, 1/16 | 32 | 0.8 | 64 × 10000 | radial density, pure moments |

## 6. Acceptance criteria (fixed before the runs)

1. Sampler vs prediction: for every run and every recorded average, |z| = |MC − prediction|/σ ≤ 3,
   and over all energy averages χ² has p > 0.01.
2. Middle-bead histogram vs predicted bin probabilities: χ² p > 0.01 per run (bins with expected
   count ≥ 10).
3. C-a: E_mix and ⟨r²⟩_mid within 3σ of the closed form at both Δτ.
4. C-b: every sample of E_L equal to −½ to 1e−12.
5. C-c: Monte Carlo within 3σ of the deterministic primitive value at η = 0.3, 0.1; the
   deterministic primitive energy decreases without bound as η → 0 (computed down to η = 10⁻³).
6. Extrapolation of E_mix(Δτ), for E1 and E2 separately: fits E_0 + aΔτ^p with p = 1 fixed,
   p = 1, 2 jointly (E_0 + aΔτ + bΔτ²), and p free. A fit is accepted if its χ² has p > 0.05 and
   E_0 moves by less than its error when the largest Δτ is dropped. The E1 and E2 values of E_0
   must agree within 2 combined standard errors.
7. Result: E_1s = E_0 from E1 with the error budget of §7; target 1e−3 hartree (D5), stretch 3e−4.

## 7. Error budget

Statistical (fit error of E_0); extrapolation model (spread of accepted fits and the drop-largest
change); projection (deterministic E_mix(T = 16) − E_mix(∞) at each Δτ, propagated); quadrature
of the slice action (bound from `check_slice_weight.py`); trial-function dependence (E1 − E2);
radial grid of the predictions (`check_transfer.py`). Each entry says how it was estimated.

## 8. Fallback

Guided diffusion Monte Carlo, if the sampler fails criterion 1 or 3 and the failure cannot be
traced within the time available. Not expected to be needed on this schedule; if it is, the
article reports the failure.

## 9. Comparison with the central reading

Kole and De Raedt, Table II: β = 20, m = 400 (τ = 0.05): −0.496 ± 0.004; β = 20, m = 800
(τ = 0.025): −0.503 ± 0.005; β = 40, m = 800 (τ = 0.05): −0.498 ± 0.006 (arXiv v1, via ar5iv,
fetched 2026-11-26). Their claim that the discretisation error is hidden in the noise is tested
against E_eig(τ) at τ = 0.05 and 0.025 and against the τ-derivative estimator −d ln λ_0/dτ, the
β → ∞ limit of −∂ ln Ẑ_m/∂β at fixed m.

Correction of wording (2026-11-27, Claude audit C1.3; no change to what was computed): the
derivative at fixed m gives −(1/m) ∂_τ ln Tr T_τ^m, which tends to −d ln λ_0/dτ as m → ∞ at fixed τ,
not as β → ∞ at fixed m. Because Ẑ_m is infinite for hydrogen, the estimator is evaluated for the
s-wave slice operator.

## Addendum (2026-11-26, about 18:30, after the C runs and run E1 at Δτ = 1/2 had finished, before any other E1, E2, P or R result was seen)

§6 item 7 did not say which accepted fit gives the central value. Rule: the central E_0 is the
accepted fit with the fewest parameters (p = 1 fixed if accepted, otherwise the joint p = 1, 2
fit, otherwise p free). Its fit error is the statistical entry. The extrapolation entry is the
largest |E_0(other accepted fit) − E_0(central)|, combined in quadrature with the change of the
central E_0 when the largest Δτ is dropped. The projection entry is the largest deterministic
|E_mix(T = 16) − E_mix(∞)| over the E1 points. Entries are combined in quadrature.

## Addendum 2 (2026-11-26, about 19:00, after all runs): what changed after the results were seen

Recorded here so that nothing post hoc is mistaken for pre-registered. The article reports each.

1. Histogram test (§6 item 2). The pre-registered threshold (expected count ≥ 10 in total) failed
   for E1 at Δτ = 1/2 and 1/16, entirely through tail bins in which most chains have zero counts,
   where the chain-to-chain error is not usable (`code/analyze.py`, section 2, prints both). The
   added test keeps bins with ≥ 20 expected counts per chain and merges the rest into one bin.
2. Criterion 1 failed as written for one average: ⟨r⟩_mid in E2 at Δτ = 1/2, z = −3.25 (the other
   two moments of the same bead at +2.8 and −2.8). `code/check_warmup.py` (not a warm-up effect)
   and `code/check_e2_dt05.py` (same setting, new seed, 4× statistics: z = −0.76) were added.
3. `code/check_bias_dt05.py` was added after E1 at Δτ = 1/2 and 1/4 came out at z = +1.3 and +1.9
   (repeat at Δτ = 1/2, T = 8, 4× statistics: z = +0.53).
4. One secondary fit, not pre-registered, is reported beside the central value: E1 and E2 jointly
   with a common E_0. It does not enter the budget.
5. The radial figure uses Δτ = 1/8 rather than the smallest Δτ = 1/16, because at 1/16 the
   finite-Δτ displacement from 4r²e^{−2r} is below the run's resolution (p = 0.49); both are
   reported.
None of the repeats enters a fit or the budget.
