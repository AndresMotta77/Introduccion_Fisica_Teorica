"""
hydrogen_pigs -- the hydrogen ground state from a projected path integral with the
Kole-De Raedt slice action (P003, Guide 15 Project 04).

Quick start:

    from hydrogen_pigs import RunConfig, simulate, OBS_E_MIX
    result = simulate(RunConfig(dtau=0.25, T=16, alpha=0.8, n_chains=16, n_blocks=40))
    print(result.summary())

Modules
    constants      units (D = 1/2), model codes, observable indices
    rng            per-chain xoshiro256+ generators
    slice_action   the Kole-De Raedt slice action I(x, y) (and the primitive one)
    trial          trial functions and local energies
    moves          staging and end moves (detailed balance)
    paths          starting paths
    sampler        the chain loop, RunConfig, RunResult, simulate()
    statistics     errors, blocking, histogram tests, extrapolation fits
    reference      deterministic checks: slice-operator predictions, radial solver,
                   oscillator closed forms
"""
from .constants import *            # noqa: F401,F403
from .sampler import RunConfig, RunResult, simulate, load_result   # noqa: F401
