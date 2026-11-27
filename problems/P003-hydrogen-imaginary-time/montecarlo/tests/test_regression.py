"""
The refactored package reproduces the original code bit for bit.

The numbers in the article, and the code under audit, come from the original
scripts in ../code/. This package is a rewrite for readability. These tests run the
same configurations with the same seeds and require IDENTICAL output (block
averages, histograms, acceptance counts and final paths), so every result of the
original code applies to this package unchanged.

  * fast: five short runs recorded from the original code by
    tests/fixtures/make_regression_fixture.py (Coulomb with two segment lengths,
    oscillator, primitive control, exact trial function)
  * slow (pytest -m slow): a full production job, E1 at dtau = 1/2 (64 chains x
    16000 sweeps, about a minute), against results/raw/E1_a0.8_dt0.5.npz
"""
import json
import os

import numpy as np
import pytest

from hydrogen_pigs import RunConfig, simulate
from conftest import RESULTS

HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURE = json.load(open(os.path.join(HERE, "fixtures", "regression_original.json")))


def config_from_original(k):
    """Translate the original simulate() keyword arguments into a RunConfig."""
    return RunConfig(dtau=k["dtau"], T=k["T"], alpha=k["alpha"], potential=k.get("pot", 0),
                     trial=k.get("trial", 0), eta=k.get("eta", 0.0), n_chains=k["nchains"],
                     n_warmup=k["nwarm"], n_blocks=k["nblocks"], block_size=k["bsize"],
                     segment_time=k["lseg_time"], seed=k["seed"])


@pytest.mark.parametrize("name", sorted(FIXTURE))
def test_identical_to_original_code(name):
    case = FIXTURE[name]
    cfg = config_from_original(case["kwargs"])
    assert cfg.n_slices == case["M"] and cfg.segment_slices == case["lseg"]
    res = simulate(cfg)
    assert np.array_equal(res.block_means, np.array(case["outs"]))
    assert np.array_equal(res.histograms, np.array(case["hists"]))
    assert np.array_equal(res.acceptance, np.array(case["accs"]))
    assert np.array_equal(res.final_paths, np.array(case["xs"]))


@pytest.mark.slow
def test_full_production_job_identical():
    path = os.path.join(RESULTS, "raw", "E1_a0.8_dt0.5.npz")
    if not os.path.exists(path):
        pytest.skip("results/raw/E1_a0.8_dt0.5.npz not found")
    stored = np.load(path)
    cfg = RunConfig(dtau=0.5, T=16.0, alpha=0.8, n_chains=64, n_warmup=1000, n_blocks=300,
                    block_size=50, segment_time=1.0, seed=1000)      # run_all.py, job E1 dt0.5
    res = simulate(cfg)
    assert np.array_equal(res.block_means, stored["outs"])
    assert np.array_equal(res.histograms, stored["hists"])
    assert np.array_equal(res.acceptance, stored["accs"])
