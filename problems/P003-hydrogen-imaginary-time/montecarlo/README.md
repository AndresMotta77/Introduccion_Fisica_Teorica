# hydrogen_pigs — Monte Carlo code for P003

Path-integral ground-state Monte Carlo for the hydrogen atom with the Kole–De Raedt
slice action (Guide 15, Project 04). This folder is the readable, tested version of the
Monte Carlo code behind the article (`../article/article.pdf`).

## What the code computes

The primitive time-sliced path integral for V = −1/r is infinite (article, Sec. 2). This
code samples instead open paths x₀, …, x_M in three dimensions with probability density

    Ψ_T(x₀) · ∏ₖ w(xₖ, xₖ₊₁) · Ψ_T(x_M),     w = ρ₀ · exp(−I),   T = M·Δτ,

where ρ₀ is the free kernel and I(x, y) is the potential averaged over the Brownian
bridge from x to y (Kole and De Raedt). For V = −1/r this average is the potential of a
Gaussian charge cloud, I is bounded (−I ≤ √(2πΔτ)), and the density above has a finite
integral, so it is a genuine probability distribution (article, Sec. 3).

Measured once per sweep:

| observable | where | meaning |
|---|---|---|
| `E_mix` | the two end beads | mixed energy estimator, (E_L(x₀) + E_L(x_M))/2 |
| `r_end` | the two end beads | mixed estimator; shown only to contrast with `r_mid` |
| `r_mid`, `invr_mid`, `r2_mid` | middle bead x_{M/2} | pure estimators of ⟨r⟩, ⟨1/r⟩, ⟨r²⟩ |
| radial histogram | middle bead | counts of \|x_{M/2}\|, so 4πr²dr is already in the counts |

Atomic units, H = −½∇² + V, diffusion constant D = ½.

## Relation to `../code/`

`../code/` holds the scripts that produced every number in the article, which is also
the code under audit. This package is a rewrite of the Monte Carlo part for readability:
named configuration and result objects, one module per concern, docstrings that state
the physics. **It reproduces the original bit for bit:** same seeds give identical block
averages, histograms, acceptance counts and final paths (`tests/test_regression.py`,
five short runs and one full production job of about a million sweeps). Every result of
the original code therefore holds for this package.

One deliberate difference: a bead exactly on the nucleus (r = 0, an event of probability
zero in a run) made the original slice-action quadrature divide by zero. The package
guards that case (`slice_action._coulomb_half_integral`). Found by
`test_uniform_bound_and_equality_at_nucleus`. It changes no result.

## Layout

```
montecarlo/
├── README.md                this file
├── requirements.txt
├── pytest.ini
├── hydrogen_pigs/           the package
│   ├── constants.py         units (D = 1/2), potential and trial codes, observable indices
│   ├── rng.py               one xoshiro256+ generator per chain (reproducible in parallel)
│   ├── slice_action.py      I(x, y): Kole–De Raedt (Coulomb, oscillator), primitive, free
│   ├── trial.py             trial functions and local energies
│   ├── moves.py             staging move and end moves, with the detailed-balance argument
│   ├── paths.py             starting paths
│   ├── sampler.py           the chain loop; RunConfig, RunResult, simulate(), load_result()
│   ├── statistics.py        errors, blocking, histogram χ², extrapolation fits
│   ├── plotting.py          the figures (one function per figure, plain arrays in)
│   └── reference/           deterministic references used to verify the sampler
│       ├── transfer.py      exact finite-Δτ expectation values (slice operator on a radial grid)
│       ├── oscillator.py    closed forms for the free particle and the oscillator
│       └── radial.py        finite-difference solver for the exact 1s state
├── scripts/
│   ├── run_example.py       one run against its prediction (~20 s)
│   ├── run_production.py    the pre-registered runs of ../protocol.md (~1.5 h)
│   ├── analyze_runs.py      MC vs prediction, histogram tests, extrapolations
│   ├── make_figures.py      the eight figures below, into figures/ (~15 s)
│   └── make_spectrum_figure.py  fig9, the level errors of S04's slice operator
├── figures/                 PNG (200 dpi) and PDF of each figure
├── docs/code-guide.tex/.pdf a written guide to this code (algorithm, modules, tests)
└── tests/                   pytest suite (see below) and the regression fixture
```

## Running it

Python 3.11 or later with numpy, scipy, numba and pytest (`pip install -r requirements.txt`).
From this folder:

```python
from hydrogen_pigs import RunConfig, simulate, OBS_E_MIX
result = simulate(RunConfig(dtau=0.25, T=16, alpha=0.8, n_chains=32, n_blocks=60, segment_time=1.0))
print(result.summary())
energy, error = result.estimate(OBS_E_MIX)
```

```
python scripts/run_example.py        # one run vs its exact finite-dtau prediction
python scripts/run_production.py     # all production runs (skips those already in results/raw)
python scripts/analyze_runs.py       # the Monte Carlo analysis of results/raw
python scripts/make_figures.py       # the figures, into figures/
```

The first call compiles the numba functions (about 20 s); they are cached afterwards. The
chains of a run are spread over all cores.

## Tests

```
python -m pytest              # 70 tests, about 40 s
python -m pytest -m slow      # full production job vs results/raw (about 1 min)
```

`tests/test_report.txt` is the output of the last full run (all 71 tests).

| file | what it verifies | against | what it would not catch |
|---|---|---|---|
| `test_rng.py` | generator reproducible, uniform and normal moments, independent streams for consecutive seeds, first values | a pure-Python reimplementation; exact moments | high-dimensional correlations |
| `test_slice_action.py` | Coulomb action on typical pairs and with a bead near the nucleus (error < 1e-6), and just above the grading threshold (error < 5e-6, audit C1.2); symmetry; −I ≤ √(2πΔτ) with equality at the nucleus; I/Δτ → V as Δτ → 0; oscillator closed form; primitive and free | adaptive quadrature (S04); the u-integral without substitution; simulated Brownian bridges | an error in the definition of the action itself (the bridge formula is checked by simulation) |
| `test_moves_detailed_balance.py` | end-bead and middle-bead moments for four combinations of path and segment length, plus a check that a wrong distribution is detected | exact Gaussian marginals of the free particle and the oscillator | errors specific to the Coulomb action |
| `test_reference_solutions.py` | slice-operator eigenvalues, oscillator closed forms, stored predictions; radial solver; divergence of the primitive control | S04 Table 1; closed forms; the original `predictions.json`; exact 1s values | an error in S04's kernel shared with the bridge formula |
| `test_sampler_vs_prediction.py` | every hydrogen average and the radial histogram at Δτ = 1/2; that the histogram test rejects 4r²e^{−2r} at that Δτ; zero variance with the exact trial function; primitive control | exact finite-Δτ predictions (`reference/transfer.py`) | biases that only appear at small Δτ (covered by the production runs) |
| `test_plotting.py` | every figure function runs and writes PNG and PDF | synthetic data | what the figures show (checked by eye) |
| `test_regression.py` | identical output to the original code | `tests/fixtures/regression_original.json`; `results/raw/E1_a0.8_dt0.5.npz` | — |

Statistical tests use fixed seeds, so they pass or fail deterministically; their tolerance
is four standard errors. `tests/fixtures/make_regression_fixture.py` regenerates the
regression fixture from `../code/` (it was run once, on 2026-11-27, before the rewrite).

## Figures

`python scripts/make_figures.py` writes these to `figures/` (PNG and PDF):

| file | shows |
|---|---|
| `fig1_energy_vs_dtau` | mixed energy against Δτ for two trial functions, with the exact finite-Δτ predictions, the fits and the eigenvalue energy; below, each point's deviation from its prediction |
| `fig2_radial_density` | middle-bead radial histogram at Δτ = 1/8 against its prediction and against 4r²e^{−2r}, with residuals |
| `fig3_sampled_paths` | one sampled path in the x–y plane, and the bead distance against imaginary time for twelve chains |
| `fig4_slice_potential` | the potential one slice sees, I(x, x; Δτ)/Δτ, against −1/r: finite at the nucleus, bounded by −√(2π/Δτ) |
| `fig5_z_scores` | all 84 Monte Carlo averages against their exact predictions, in standard errors |
| `fig6_primitive` | the primitive weight's energy as the cutoff η → 0, against the Kole–De Raedt value |
| `fig7_mixed_vs_pure` | ⟨r⟩ from the end beads (mixed) and from the middle bead (pure) against Δτ |
| `fig8_diagnostics` | block averages of a run, and blocking curves showing the quoted errors are right |
| `fig9_s04_spectrum` | E_nl(Δτ) − E_n of the slice operator for n ≤ 3, l ≤ 2, from S04 (`scripts/make_spectrum_figure.py`) |

## How the article's results map to the code

| article | produced by |
|---|---|
| slice potential figure | `figures/fig4_slice_potential`, from `slice_action.py` |
| primitive divergence figure | `figures/fig6_primitive` |
| level errors of the slice operator | `figures/fig9_s04_spectrum`, `scripts/make_spectrum_figure.py`, from S04's audited tables |
| sampled paths, z-scores | `figures/fig3_sampled_paths`, `figures/fig5_z_scores` |
| Table 1 (MC vs prediction), energy vs Δτ figure, extrapolations | `scripts/run_production.py` + `scripts/analyze_runs.py` (article tables: `../code/analyze.py`); `figures/fig1_energy_vs_dtau` |
| radial histogram figure | job `R_a0.8_dt0.125_T32`; `figures/fig2_radial_density`; the p-values in the article come from `../code/check_hist_cov.py` (bin covariance, Gemini audit F1.1), since `statistics.histogram_chi2` is the diagonal statistic |
| mixed vs pure ⟨r⟩ figure | jobs `R_*`; `figures/fig7_mixed_vs_pure` |
| controls a–c | jobs `Ca_*`, `Cb_*`, `Cc_*`; `reference/oscillator.py`, `reference/transfer.primitive_operator` |
| slice-action accuracy (Sec. 4) | `tests/test_slice_action.py` |

## Provenance

Written on 2026-11-27 by Claude (`claude-opus-5-5`, effort `unknown`) as principal
investigator, at the user's request, as a refactor of `../code/` (written 2026-11-26).
Neither went through the prompt0 → solver → audit loop. Two audits of code and results
reviewed `../code/` on 2026-11-27: a Claude audit that combined scripts written and run by a
separate agent with the author's own review (`../audit/claude-audit-1.md`), and a Gemini audit
without code execution (`../audit/audit-report-results-1.md`). The regression tests carry their
conclusions over to this package. The documents in `docs/` and `../entrega-final/` were audited
once more (`../audit/audit-report-deliverables-1.md`).
