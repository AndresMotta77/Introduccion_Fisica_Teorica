"""
Tests of the slice action I(x, y) (hydrogen_pigs/slice_action.py).

References, none of which uses the code under test:
  * adaptive quadrature of the same phi integral (S04's I_coulomb_quad, audited in S04)
  * a second route: the u-integral of <V> = -erf(a/b)/a without the phi substitution
  * the oscillator closed form I = dtau (x^2 + x.y + y^2)/6 + dtau^2/4
  * exact properties: symmetry in x <-> y, the bound -I <= sqrt(2 pi dtau) with
    equality at x = y = 0, and I/dtau -> V(x) as dtau -> 0 with x = y.
What these would not catch: an error in the bridge formula <V> = -erf(a/b)/a itself,
which both quadrature references share; it is checked against direct simulation of
Brownian bridges in test_bridge_average_by_simulation.
"""
import numpy as np
import pytest
from scipy.integrate import quad
from scipy.special import erf

from hydrogen_pigs.constants import POT_COULOMB, POT_HARMONIC, POT_PRIMITIVE, POT_FREE, D
from hydrogen_pigs.slice_action import slice_action, gauss_legendre

GL = gauss_legendre(16)
SQPI = np.sqrt(np.pi)


def action(x, y, dtau, pot=POT_COULOMB, eta=0.0):
    return slice_action(x[0], x[1], x[2], y[0], y[1], y[2], dtau, pot, eta, *GL)


def h(z):
    return 2/SQPI if z < 1e-8 else erf(z)/z


def reference_phi(x, y, dtau):
    """Adaptive quadrature of -(1/2) sqrt(dtau/D) int_0^pi h(z(phi)) dphi (S04)."""
    L = np.sqrt(D*dtau)

    def f(phi):
        a = np.linalg.norm(np.cos(phi/2)**2*x + np.sin(phi/2)**2*y)
        return h(a/(L*np.sin(phi)))
    fx, fy = np.linalg.norm(x)/L, np.linalg.norm(y)/L
    pts = sorted({c*fx for c in (0.1, 1, 10) if 0 < c*fx < 1} |
                 {np.pi - c*fy for c in (0.1, 1, 10) if 0 < c*fy < 1})
    val = quad(f, 0, np.pi, epsabs=1e-15, epsrel=1e-13, limit=500, points=pts or None)[0]
    return -0.5*np.sqrt(dtau/D)*val


def reference_u(x, y, dtau):
    """int_0^dtau du <V>_u with b^2 = 4 D u (dtau - u)/dtau, no substitution."""
    def f(u):
        t = u/dtau
        a = np.linalg.norm((1 - t)*x + t*y)
        b = np.sqrt(4*D*u*(dtau - u)/dtau)
        return -1/a if b == 0 else -h(a/b)/b
    return quad(f, 0, dtau, epsabs=1e-14, epsrel=1e-12, limit=500)[0]


def typical_pairs(rng, dtau, n):
    r = rng.gamma(3.0, 0.5, size=n)                      # radii distributed like |psi_1s|^2
    u = rng.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    x = r[:, None]*u
    return x, x + np.sqrt(dtau)*rng.normal(size=(n, 3))


@pytest.mark.parametrize("dtau", [0.5, 0.125, 0.03125])
def test_coulomb_typical_pairs(dtau):
    rng = np.random.default_rng(1)
    X, Y = typical_pairs(rng, dtau, 40)
    err = max(abs(action(x, y, dtau) - reference_phi(x, y, dtau)) for x, y in zip(X, Y))
    assert err < 1e-6


@pytest.mark.parametrize("dtau", [0.5, 0.125, 0.03125])
@pytest.mark.parametrize("c", [1e-4, 1e-3, 1e-2, 0.1])
def test_coulomb_bead_near_nucleus(dtau, c):
    """One bead at c sqrt(dtau) from the nucleus: the graded panels are needed here
    (a single 32-point panel failed this test with error 4.6e-4)."""
    rng = np.random.default_rng(2)
    for _ in range(4):
        d = rng.normal(size=3); d /= np.linalg.norm(d)
        x = c*np.sqrt(dtau)*d
        y = x + np.sqrt(dtau)*rng.normal(size=3)
        assert abs(action(x, y, dtau) - reference_phi(x, y, dtau)) < 1e-6
        assert abs(action(y, x, dtau) - reference_phi(y, x, dtau)) < 1e-6


@pytest.mark.parametrize("dtau", [0.5, 0.125, 0.03125])
@pytest.mark.parametrize("rho", [0.40, 0.41, 0.43, 0.45])
def test_coulomb_bead_just_above_grading_threshold(dtau, rho):
    """One bead at rho sqrt(D dtau) with rho just above the grading threshold 0.4, where
    the panels are no longer graded. This is the least accurate region (audit C1.2: the
    error reaches 1.8e-6 at dtau = 1/2), so the tolerance here is 5e-6, not 1e-6."""
    rng = np.random.default_rng(4)
    worst = 0.0
    for _ in range(6):
        d = rng.normal(size=3); d /= np.linalg.norm(d)
        x = rho*np.sqrt(D*dtau)*d
        y = x + np.sqrt(dtau)*rng.normal(size=3)
        worst = max(worst, abs(action(x, y, dtau) - reference_phi(x, y, dtau)),
                    abs(action(y, x, dtau) - reference_phi(y, x, dtau)))
    assert worst < 5e-6


def test_coulomb_against_u_integral():
    rng = np.random.default_rng(3)
    for dtau in (0.5, 0.03125):
        for _ in range(5):
            x = rng.normal(size=3); y = x + np.sqrt(dtau)*rng.normal(size=3)
            assert abs(action(x, y, dtau) - reference_u(x, y, dtau)) < 1e-6


def test_bridge_average_by_simulation():
    """I(x, y) from simulated Brownian bridges (Euler discretisation of the bridge,
    trapezium in time), independent of the Gaussian-marginal formula."""
    rng = np.random.default_rng(4)
    dtau, n_steps, n_paths = 0.25, 100, 20000
    x = np.array([0.6, -0.2, 0.3]); y = np.array([0.1, 0.5, -0.4])
    t = np.linspace(0, 1, n_steps + 1)
    W = np.concatenate([np.zeros((n_paths, 1, 3)),
                        np.cumsum(rng.normal(size=(n_paths, n_steps, 3))*np.sqrt(dtau/n_steps), axis=1)],
                       axis=1)                                   # free walk, variance dtau t
    bridge = W - t[None, :, None]*W[:, -1:, :]                   # pinned at both ends
    Y = (1 - t)[None, :, None]*x + t[None, :, None]*y + bridge
    invr = 1/np.linalg.norm(Y, axis=2)
    per_path = -dtau*(0.5*invr[:, 0] + invr[:, 1:-1].sum(axis=1) + 0.5*invr[:, -1])/n_steps
    est, err = per_path.mean(), per_path.std()/np.sqrt(n_paths)
    assert abs(est - action(x, y, dtau)) < 5*err + 2e-4          # 2e-4: time discretisation


def test_harmonic_closed_form():
    rng = np.random.default_rng(5)
    for dtau in (0.5, 0.125, 0.03125):
        for _ in range(20):
            x = rng.normal(size=3); y = x + np.sqrt(dtau)*rng.normal(size=3)
            closed = dtau*(x@x + x@y + y@y)/6 + dtau**2/4
            assert abs(action(x, y, dtau, POT_HARMONIC) - closed) < 1e-12


def test_symmetry():
    rng = np.random.default_rng(6)
    for dtau in (0.5, 0.0625):
        for _ in range(20):
            x = rng.normal(size=3)*rng.choice([1e-3, 0.1, 1.0])
            y = x + np.sqrt(dtau)*rng.normal(size=3)
            assert abs(action(x, y, dtau) - action(y, x, dtau)) < 1e-12


def test_uniform_bound_and_equality_at_nucleus():
    """-I <= sqrt(2 pi dtau) for every pair; equality when both beads are on the nucleus."""
    rng = np.random.default_rng(7)
    for dtau in (0.5, 0.125, 0.03125):
        bound = np.sqrt(2*np.pi*dtau)
        assert abs(-action(np.zeros(3), np.zeros(3), dtau) - bound) < 1e-12
        for _ in range(50):
            x = rng.normal(size=3)*rng.choice([1e-3, 0.1, 1.0])
            y = rng.normal(size=3)*rng.choice([1e-3, 0.1, 1.0])
            assert -action(x, y, dtau) <= bound*(1 + 1e-12)
            assert action(x, y, dtau) < 0                       # attractive potential


def test_small_dtau_limit():
    """I(x, x; dtau)/dtau -> V(x) = -1/|x| as dtau -> 0."""
    x = np.array([0.3, 0.4, 1.2])                                # |x| = 1.3
    for dtau, tol in ((1e-4, 1e-4), (1e-6, 1e-6)):
        assert abs(action(x, x, dtau)/dtau + 1/1.3) < tol


def test_primitive_and_free():
    x = np.array([0.0, 0.05, 0.0]); y = np.array([0.0, 0.0, 2.0])
    dtau, eta = 0.25, 0.1
    assert action(x, y, dtau, POT_PRIMITIVE, eta) == pytest.approx(-0.5*dtau*(1/eta + 1/2.0), abs=1e-15)
    assert action(x, y, dtau, POT_FREE) == 0.0
