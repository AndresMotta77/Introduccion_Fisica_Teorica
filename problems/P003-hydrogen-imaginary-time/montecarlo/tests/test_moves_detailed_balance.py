"""
Detailed balance of the moves, tested against exact marginals.

For the free particle (I = 0) and for the oscillator, with a Gaussian trial function,
the sampled density is Gaussian and its marginals are known in closed form
(hydrogen_pigs/reference/oscillator.py). If the staging move or the end moves broke
detailed balance (a wrong bridge variance, a wrong acceptance ratio, an index error
in the right-end move), the sampled end-bead and middle-bead moments would differ
from these values.

Each case uses a different segment length, so that both moves are exercised with
segments shorter than, and equal to, the whole path. Seeds are fixed, so the tests
are deterministic; the tolerance is 4 standard errors (chain-to-chain).
What these would not catch: errors specific to the Coulomb action (tested in
test_slice_action.py and test_sampler_vs_prediction.py).
"""
import numpy as np
import pytest

from hydrogen_pigs import RunConfig, simulate
from hydrogen_pigs.constants import (POT_FREE, POT_HARMONIC, TRIAL_GAUSS, OBS_E_MIX, OBS_R_END,
                                     OBS_R_MID, OBS_R2_MID)
from hydrogen_pigs.reference.oscillator import free_predictions, oscillator_predictions

Z_MAX = 4.0

CASES = [  # (dtau, T, segment_time)
    (0.5, 2.0, 1.0),      # M = 4, segments of 2 slices
    (0.5, 2.0, 2.0),      # M = 4, one segment covers the whole path
    (0.25, 4.0, 0.5),     # M = 16, segments of 2
    (0.25, 4.0, 2.0),     # M = 16, segments of 8
]


def z(result, obs, exact):
    m, e = result.estimate(obs)
    return (m - exact)/e


@pytest.mark.parametrize("dtau,T,seg_time", CASES)
def test_free_particle_marginals(dtau, T, seg_time):
    a = 0.7
    cfg = RunConfig(dtau=dtau, T=T, alpha=a, potential=POT_FREE, trial=TRIAL_GAUSS,
                    n_chains=32, n_warmup=300, n_blocks=40, block_size=50,
                    segment_time=seg_time, seed=501)
    res = simulate(cfg)
    exact = free_predictions(dtau, a, cfg.n_slices)
    assert abs(z(res, OBS_R_END, exact["r_end"])) < Z_MAX
    assert abs(z(res, OBS_R_MID, exact["r_mid"])) < Z_MAX
    assert abs(z(res, OBS_R2_MID, exact["r2_mid"])) < Z_MAX
    # the free local energy averages to 3a/2 - a^2 <r^2>_end / 2
    assert abs(z(res, OBS_E_MIX, 1.5*a - 0.5*a*a*exact["r2_end"])) < Z_MAX


@pytest.mark.parametrize("dtau,T,seg_time", CASES)
def test_oscillator_marginals(dtau, T, seg_time):
    a = 0.7
    cfg = RunConfig(dtau=dtau, T=T, alpha=a, potential=POT_HARMONIC, trial=TRIAL_GAUSS,
                    n_chains=32, n_warmup=300, n_blocks=40, block_size=50,
                    segment_time=seg_time, seed=502)
    res = simulate(cfg)
    exact = oscillator_predictions(dtau, a, cfg.n_slices)
    assert abs(z(res, OBS_E_MIX, exact["E_mix"])) < Z_MAX
    assert abs(z(res, OBS_R_END, exact["r_end"])) < Z_MAX
    assert abs(z(res, OBS_R2_MID, exact["r2_mid"])) < Z_MAX


def test_a_broken_move_is_detected():
    """The test must be able to fail: sampling with the wrong trial exponent (as if
    the end-move acceptance used the wrong Psi_T) shifts the end-bead moments."""
    dtau, T, a = 0.5, 2.0, 0.7
    cfg = RunConfig(dtau=dtau, T=T, alpha=1.0, potential=POT_FREE, trial=TRIAL_GAUSS,
                    n_chains=32, n_warmup=300, n_blocks=40, block_size=50,
                    segment_time=1.0, seed=503)
    res = simulate(cfg)
    exact_for_a = free_predictions(dtau, a, cfg.n_slices)       # what a=0.7 would give
    assert abs(z(res, OBS_R_END, exact_for_a["r_end"])) > 10
