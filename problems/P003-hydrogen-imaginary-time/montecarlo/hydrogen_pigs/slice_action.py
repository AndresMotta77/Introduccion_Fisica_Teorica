"""
The slice action I(x, y): the potential part of the weight of one time slice.

The weight of a slice of length dtau between beads x and y is

    w(x, y) = rho0(x, y; dtau) * exp(-I(x, y)),
    rho0    = (2 pi dtau)^(-3/2) exp(-|x - y|^2 / (2 dtau))      (free kernel, D = 1/2).

The free factor rho0 is never evaluated: the moves draw new beads from it exactly
(see moves.py), so only I enters the acceptance probabilities.

Kole-De Raedt action (POT_COULOMB, POT_HARMONIC)
------------------------------------------------
Jensen's inequality applied to the Feynman-Kac formula gives the lower bound

    I(x, y) = int_0^dtau du  E[ V(Y_u) ],

the potential averaged over Brownian bridges Y from x to y (article, eq. 3; S02).
At time u = t dtau the bridge is Gaussian with mean a(t) = (1 - t) x + t y and
variance sigma^2 = dtau t (1 - t) per component. With b = sqrt(2) sigma:

    Coulomb   E[-1/|Y|] = -erf(a/b)/a = -h(a/b)/b,   h(z) = erf(z)/z,  h(0) = 2/sqrt(pi)
    Harmonic  E[|Y|^2/2] = (a^2 + 3 sigma^2)/2

Substituting t = sin^2(phi/2) (so dt = sin(phi)/2 dphi and b = sqrt(D dtau) sin(phi))
turns the Coulomb integral into

    I = -(1/2) sqrt(dtau/D) int_0^pi dphi h(z(phi)),   z = |a| / (sqrt(D dtau) sin(phi)),

whose integrand is bounded (|h| <= 2/sqrt(pi)); the substitution removes the
t^(-1/2) end-point behaviour that the u-integral has when a bead sits on the nucleus.
Consequence used in the article: -I <= sqrt(2 pi dtau), with equality at x = y = 0.

Quadrature. The phi integral is split at pi/2. Each half uses n-point Gauss-Legendre,
on one panel when that half's end bead is farther than 0.4 sqrt(D dtau) from the
nucleus, and otherwise on panels graded geometrically towards the end point,
[0, rho], [rho, 4 rho], [4 rho, 16 rho], ..., where rho = |bead| / sqrt(D dtau):
near the nucleus h(z(phi)) switches from about phi/rho to 2/sqrt(pi) at phi ~ rho.
With n = 16 the error against adaptive quadrature is below 1e-7 on typical pairs, below
6e-7 with a bead near the nucleus, and up to 1.8e-6 for a bead just above the grading
threshold (Claude results audit, C1.2; tests/test_slice_action.py).

Primitive action (POT_PRIMITIVE)
--------------------------------
The trapezium rule applied to the u-integral: I = dtau (V(x) + V(y))/2, here with
V = -1/max(r, eta). Used only for the negative control: as eta -> 0 it has no limit.
"""
import math
import numpy as np
from numba import njit
from numpy.polynomial.legendre import leggauss

from .constants import POT_COULOMB, POT_PRIMITIVE, POT_FREE

SQRT_PI = math.sqrt(math.pi)
GRADING_THRESHOLD = 0.4      # grade the panels when |bead| < 0.4 sqrt(D dtau)


def gauss_legendre(n):
    """n-point Gauss-Legendre nodes and weights on [-1, 1] (contiguous copies for numba)."""
    nodes, weights = leggauss(n)
    return nodes.copy(), weights.copy()


# ------------------------------------------------------------------ Coulomb
@njit(cache=True)
def erf_over_z(z):
    """h(z) = erf(z)/z, with its Taylor series below z = 1e-4 (h(0) = 2/sqrt(pi))."""
    if z < 1e-4:
        z2 = z*z
        return (2.0/SQRT_PI)*(1.0 - z2/3.0 + z2*z2/10.0)
    return math.erf(z)/z


@njit(cache=True)
def _coulomb_integrand(phi, x0, x1, x2, y0, y1, y2, L):
    """h(z(phi)) for the bridge from x to y; L = sqrt(D dtau)."""
    s = math.sin(0.5*phi)
    t = s*s                                   # t = u/dtau = sin^2(phi/2)
    a0 = (1.0 - t)*x0 + t*y0                  # bridge mean a(t) = (1-t) x + t y
    a1 = (1.0 - t)*x1 + t*y1
    a2 = (1.0 - t)*x2 + t*y2
    a = math.sqrt(a0*a0 + a1*a1 + a2*a2)
    return erf_over_z(a/(L*math.sin(phi)))    # b = L sin(phi)


@njit(cache=True)
def _coulomb_half_integral(x0, x1, x2, y0, y1, y2, L, rho, left, gl_nodes, gl_weights):
    """int h(z(phi)) dphi over [0, pi/2] (left=True) or [pi/2, pi] (left=False).

    The right half is computed in the mirrored variable p = pi - phi, so both halves
    grade towards their own end point. rho = |end bead| / L decides the grading."""
    half = 0.5*math.pi
    total = 0.0
    lo = 0.0
    if 0.0 < rho < GRADING_THRESHOLD:
        hi = rho                              # first panel [0, rho]
    else:
        # A single panel [0, pi/2]. Also used when the bead is exactly on the nucleus
        # (rho = 0): there the integrand is smooth near phi = 0, and grading from a
        # zero-length panel would never terminate. The original code (code/slice_weight.py)
        # lacks this guard and fails for a bead at exactly r = 0, an event of
        # probability zero in a run, so no result is affected.
        hi = half
    while True:
        c = 0.5*(hi - lo); m = 0.5*(hi + lo)  # map [-1, 1] -> [lo, hi]
        for k in range(gl_nodes.shape[0]):
            p = m + c*gl_nodes[k]
            phi = p if left else math.pi - p
            total += c*gl_weights[k]*_coulomb_integrand(phi, x0, x1, x2, y0, y1, y2, L)
        if hi >= half:
            break
        lo = hi
        hi = min(4.0*hi, half)                # next panel is four times longer
    return total


@njit(cache=True)
def coulomb_action(x0, x1, x2, y0, y1, y2, dtau, gl_nodes, gl_weights):
    """Kole-De Raedt slice action for V = -1/r (negative: the potential is attractive)."""
    L = math.sqrt(0.5*dtau)                   # sqrt(D dtau)
    rho_x = math.sqrt(x0*x0 + x1*x1 + x2*x2)/L
    rho_y = math.sqrt(y0*y0 + y1*y1 + y2*y2)/L
    total = _coulomb_half_integral(x0, x1, x2, y0, y1, y2, L, rho_x, True, gl_nodes, gl_weights)
    total += _coulomb_half_integral(x0, x1, x2, y0, y1, y2, L, rho_y, False, gl_nodes, gl_weights)
    return -0.5*math.sqrt(2.0*dtau)*total     # -(1/2) sqrt(dtau/D) * integral


# ------------------------------------------------------------------ harmonic
@njit(cache=True)
def harmonic_action(x0, x1, x2, y0, y1, y2, dtau, gl_nodes, gl_weights):
    """Kole-De Raedt slice action for V = r^2/2 (one Gauss-Legendre panel on [0, pi]).

    Closed form, used in the tests: I = dtau (x^2 + x.y + y^2)/6 + dtau^2/4."""
    total = 0.0
    c = 0.5*math.pi
    for k in range(gl_nodes.shape[0]):
        phi = c*(gl_nodes[k] + 1.0)
        s = math.sin(0.5*phi)
        t = s*s
        a0 = (1.0 - t)*x0 + t*y0
        a1 = (1.0 - t)*x1 + t*y1
        a2 = (1.0 - t)*x2 + t*y2
        sig2 = dtau*t*(1.0 - t)                       # bridge variance per component
        v = 0.5*(a0*a0 + a1*a1 + a2*a2 + 3.0*sig2)    # E[|Y|^2 / 2]
        total += c*gl_weights[k]*0.5*math.sin(phi)*v  # dt = sin(phi)/2 dphi
    return dtau*total


# ------------------------------------------------------------------ primitive
@njit(cache=True)
def primitive_action(x0, x1, x2, y0, y1, y2, dtau, eta):
    """Primitive (symmetric Trotter) action dtau (V(x) + V(y))/2, V = -1/max(r, eta)."""
    rx = max(math.sqrt(x0*x0 + x1*x1 + x2*x2), eta)
    ry = max(math.sqrt(y0*y0 + y1*y1 + y2*y2), eta)
    return -0.5*dtau*(1.0/rx + 1.0/ry)


# ------------------------------------------------------------------ dispatcher
@njit(cache=True)
def slice_action(x0, x1, x2, y0, y1, y2, dtau, potential, eta, gl_nodes, gl_weights):
    """I(x, y) for the selected potential (see constants.py for the codes)."""
    if potential == POT_COULOMB:
        return coulomb_action(x0, x1, x2, y0, y1, y2, dtau, gl_nodes, gl_weights)
    if potential == POT_PRIMITIVE:
        return primitive_action(x0, x1, x2, y0, y1, y2, dtau, eta)
    if potential == POT_FREE:
        return 0.0
    return harmonic_action(x0, x1, x2, y0, y1, y2, dtau, gl_nodes, gl_weights)


@njit(cache=True)
def slice_action_between(path, i, j, dtau, potential, eta, gl_nodes, gl_weights):
    """I(path[i], path[j]) for a path stored as an (n_beads, 3) array."""
    return slice_action(path[i, 0], path[i, 1], path[i, 2], path[j, 0], path[j, 1], path[j, 2],
                        dtau, potential, eta, gl_nodes, gl_weights)
