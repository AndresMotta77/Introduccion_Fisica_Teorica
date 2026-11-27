"""
Tests of the deterministic references (hydrogen_pigs/reference/), before they are
used to judge the sampler.

  * slice operator: its top eigenvalue gives S04's E_1s(dtau) (S04 Table 1, R = 80
    reference grid); with the oscillator kernel it reproduces the closed forms derived
    from S03's kernel; and it reproduces the predictions stored in
    results/predictions.json by the original code.
  * radial solver: E_1s, <r>, <1/r>, <r^2> and the bin probabilities of 4 r^2 e^{-2r}.
  * primitive control: the eigenvalue energy has no limit as eta -> 0.
"""
import json
import os

import numpy as np
import pytest
from scipy.integrate import quad

from hydrogen_pigs.reference import transfer, oscillator, radial
from conftest import RESULTS

S04_TABLE1 = {0.5: -0.478746265792, 0.125: -0.495292262030}


@pytest.mark.parametrize("dtau", sorted(S04_TABLE1))
def test_eigenvalue_energy_matches_S04(dtau):
    r, w, A = transfer.build_operator(dtau)
    lam, _ = transfer.top_eigenpairs(A)
    assert abs(-np.log(lam[0])/dtau - S04_TABLE1[dtau]) < 1e-9


def test_oscillator_operator_matches_closed_form():
    dtau, a = 0.5, 0.7
    r, w, A = transfer.build_operator(dtau, R=12.0, kind="harmonic")
    u = r*np.exp(-a*r**2/2)
    E_L = 1.5*a + (1 - a**2)*r**2/2
    edges = np.arange(0, 12.25, 0.25)
    for M in (4, 16, 64):
        p = transfer.predict(r, w, A, dtau, M, u, E_L, edges)
        c = oscillator.oscillator_predictions(dtau, a, M)
        assert abs(p["E_mix"] - c["E_mix"]) < 1e-9
        assert abs(p["r2_mid"] - c["r2_mid"]) < 1e-9
        assert abs(p["E_eig"] - c["E_eig"]) < 1e-9


def test_oscillator_fixed_point_is_kappa():
    for dtau in (0.5, 0.125):
        g = oscillator.oscillator_exponents(dtau, 0.3, 2000)[-1]
        assert abs(g - np.sqrt(1 + dtau**2/12)) < 1e-12


@pytest.mark.skipif(not os.path.exists(os.path.join(RESULTS, "predictions.json")),
                    reason="results/predictions.json not found")
def test_reproduces_stored_predictions():
    stored = json.load(open(os.path.join(RESULTS, "predictions.json")))["runs"]["E1_a0.8_dt0.5"]
    p = transfer.hydrogen_predictions(0.5, 16.0, 0.8)
    for key in ("E_mix", "r_end", "r_mid", "invr_mid", "r2_mid", "E_eig", "E_mix_inf"):
        assert abs(p[key] - stored[key]) < 1e-12
    assert np.max(np.abs(p["P_mid"] - np.array(stored["P_mid"]))) < 1e-12


def test_radial_solver_against_exact_1s():
    edges = np.arange(0.0, 10.0 + 1e-9, 0.25)
    out = radial.hydrogen_1s(bin_edges=edges)
    assert abs(out["E"] + 0.5) < 1e-8
    assert abs(out["r"] - 1.5) < 1e-6
    assert abs(out["invr"] - 1.0) < 1e-6
    assert abs(out["r2"] - 3.0) < 1e-6
    exact = np.array([quad(lambda r: 4*r**2*np.exp(-2*r), lo, hi)[0]
                      for lo, hi in zip(edges[:-1], edges[1:])])
    assert np.max(np.abs(out["P_bin"] - exact)) < 1e-6


def test_primitive_control_diverges():
    """E_eig(eta) of the primitive weight decreases without bound as eta -> 0,
    roughly as -1/eta (values from the original predict_all.out)."""
    energies = {}
    for eta in (0.1, 0.01, 0.001):
        r, w, A = transfer.primitive_operator(0.25, eta)
        lam, _ = transfer.top_eigenpairs(A)
        energies[eta] = -np.log(lam[0])/0.25
    assert energies[0.1] > energies[0.01] > energies[0.001]
    assert energies[0.01] == pytest.approx(-48.30, abs=0.05)
    assert 0.001*energies[0.001] < -0.9
