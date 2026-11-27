# P003 code: projected path-integral Monte Carlo for hydrogen with the Kole–De Raedt action

Written 2026-11-26 by Claude (`claude-opus-5-5`, effort `unknown`) as principal investigator, in
the project session, after the user moved the deadline to 2026-11-27 and decided that the code,
runs and article draft would be done this way, with one Gemini audit
(`../audit/audit-prompt-results-1.md`). None of this code went through the prompt0 → solver →
audit loop, and PLAN step 2.1 ("no program generated as a whole enters the code") was not
followed. The plan and the protocol are in `../PLAN.md` and `../protocol.md`.

## What each file does

| file | role | checked by |
|---|---|---|
| `slice_weight.py` | slice action I(x, x′) of the Kole–De Raedt weight (Coulomb, oscillator, primitive with cutoff) | `check_slice_weight.py` |
| `pigs.py` | the sampler: open paths with trial-function ends, staging and end moves, estimators, RNG | runs vs `transfer.py` predictions; `check_bias_dt05.py` |
| `transfer.py` | deterministic predictions: s-wave slice operator on a radial grid (kernel copied from S04), oscillator closed forms | `check_transfer.py` |
| `radial_solver.py` | independent radial reference (finite differences + Richardson) | itself, against exact values printed afterwards |
| `run_all.py` | the pre-registered runs of `../protocol.md` §5 → `../results/raw/*.npz` | |
| `predict_all.py` | predictions for every run, primitive control down to η = 10⁻³, Table II numbers → `../results/predictions.json` | |
| `predict_curves.py` | noise-free curves for the figures → `../results/curves.json` | |
| `analyze.py` | statistics, histogram tests, fits, error budget, tables, figures, `numbers.tex` | |
| `check_bias_dt05.py` | added after two E1 points came out 1.3σ and 1.9σ high | |
| `check_warmup.py` | added after one middle-bead average came out at z = −3.25: first vs second half of every run | |
| `check_e2_dt05.py` | repeat of that setting with a new seed and 4× statistics | |
| `check_hist_cov.py` | added after the Gemini results audit (F1.1): histogram tests with the bin covariance and the sum-to-one constraint (exact null of the diagonal statistic, Hotelling's T²) → `../results/hist_cov.json`, `../results/tables/numbers_hist.tex`, which overrides the histogram p-values of `numbers.tex` | |
| `check_primitive_EL.py` | added after the Gemini results audit (F1.2): mixed energy of the cut Hamiltonian for control C-c, against the Coulomb local energy that the sampler and predictor both average | |
| `_quick.py`, `_tune.py`, `_proj.py` | pilot runs before the protocol (tuning, projection bias) | |

Every script prints to a `.out` file of the same name. Failed first runs are kept as `*.run1.out`:
`check_slice_weight.run1.out` (one 32-point panel failed near the nucleus) and
`predict_all.run1.out` (primitive kink not on a panel edge; 9e-5 grid error at η = 0.3).

## How to reproduce

Python 3.13, numpy 2.5.3, scipy 1.18.1, numba 0.68.1, matplotlib. From this folder:

```
python check_slice_weight.py > check_slice_weight.out
python check_transfer.py     > check_transfer.out
python radial_solver.py      > radial_solver.out
python run_all.py            > ../results/run_all.log      # about 1.5 h on 2 cores
python predict_all.py        > predict_all.out
python predict_curves.py     > predict_curves.out
python analyze.py            > ../results/analyze.out
python check_hist_cov.py     > check_hist_cov.out          # after analyze.py; writes numbers_hist.tex
python check_primitive_EL.py > check_primitive_EL.out
```

Then compile `../article/article.tex` (it inputs `../results/tables/*.tex` and the figures).
Seeds are fixed in `run_all.py`; each chain has its own generator, so results do not depend on
thread scheduling. `run_all.py` skips jobs whose `.npz` exists.

## Units and conventions

Atomic units, H = −½∇² − 1/r, D = ½ (a free step has variance Δτ per component). Trial function
Ψ_T = e^{−αr}. M slices, T = MΔτ, beads x_0 … x_M; the middle bead is x_{M/2}. Histogram bins of
0.25 bohr on [0, 10] plus one overflow bin, counting |x_{M/2}|, so the bin fractions estimate the
radial probability directly.
