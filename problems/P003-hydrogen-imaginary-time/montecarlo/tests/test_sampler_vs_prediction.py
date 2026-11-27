"""
End-to-end tests of the hydrogen sampler against the exact expectation values of the
same finite-dtau object (hydrogen_pigs/reference/transfer.py).

These are the tests that matter for the article: they check the distribution the
sampler draws, not only the energy. Short runs at a large time step keep them fast;
the production runs (scripts/run_production.py) repeat the comparison at every dtau
(article, Table 1). Seeds are fixed, so the outcome is deterministic.
"""
import numpy as np
import pytest

from hydrogen_pigs import RunConfig, simulate
from hydrogen_pigs.constants import (OBS_E_MIX, OBS_R_END, OBS_R_MID, OBS_INV_R_MID, OBS_R2_MID,
                                     POT_PRIMITIVE)
from hydrogen_pigs.reference import transfer
from hydrogen_pigs.statistics import histogram_chi2

Z_MAX = 4.0


@pytest.fixture(scope="module")
def hydrogen_run():
    cfg = RunConfig(dtau=0.5, T=6.0, alpha=0.8, n_chains=32, n_warmup=500, n_blocks=60,
                    block_size=50, segment_time=1.0, seed=601)
    return cfg, simulate(cfg), transfer.hydrogen_predictions(0.5, 6.0, 0.8)


@pytest.mark.parametrize("obs,key", [(OBS_E_MIX, "E_mix"), (OBS_R_END, "r_end"),
                                     (OBS_R_MID, "r_mid"), (OBS_INV_R_MID, "invr_mid"),
                                     (OBS_R2_MID, "r2_mid")])
def test_averages_match_prediction(hydrogen_run, obs, key):
    cfg, res, pred = hydrogen_run
    m, e = res.estimate(obs)
    assert abs(m - pred[key])/e < Z_MAX


def test_radial_histogram_matches_prediction(hydrogen_run):
    cfg, res, pred = hydrogen_run
    test = histogram_chi2(res.histograms, pred["P_mid"])
    assert test["p"] > 1e-3


def test_histogram_test_can_fail(hydrogen_run):
    """The same histogram against the exact 4 r^2 e^{-2r} bins: at dtau = 1/2 the
    sampled distribution is measurably not the exact one."""
    from hydrogen_pigs.reference import radial
    cfg, res, pred = hydrogen_run
    edges = np.arange(0.0, 10.0 + 1e-9, 0.25)
    P = radial.hydrogen_1s(bin_edges=edges)["P_bin"]
    P = np.append(P, 1 - P.sum())                          # overflow bin
    assert histogram_chi2(res.histograms, P)["p"] < 1e-6


def test_exact_trial_function_has_zero_variance():
    cfg = RunConfig(dtau=0.25, T=4.0, alpha=1.0, n_chains=8, n_warmup=50, n_blocks=10,
                    block_size=10, segment_time=1.0, seed=602)
    res = simulate(cfg)
    assert np.max(np.abs(res.block_means[:, :, OBS_E_MIX] + 0.5)) < 1e-12


def test_primitive_control_matches_its_prediction():
    """With a cutoff the primitive weight is finite and the sampler must reproduce it."""
    eta, dtau, T, alpha = 0.3, 0.25, 6.0, 0.8
    cfg = RunConfig(dtau=dtau, T=T, alpha=alpha, potential=POT_PRIMITIVE, eta=eta, n_chains=32,
                    n_warmup=500, n_blocks=40, block_size=50, segment_time=1.0, seed=603)
    res = simulate(cfg)
    r, w, A = transfer.primitive_operator(dtau, eta)
    M = cfg.n_slices
    edges = np.concatenate([np.arange(0, 10.25, 0.25), [25.0]])
    p = transfer.predict(r, w, A, dtau, M, r*np.exp(-alpha*r), -alpha**2/2 + (alpha - 1)/r, edges)
    m, e = res.estimate(OBS_E_MIX)
    assert abs(m - p["E_mix"])/e < Z_MAX
