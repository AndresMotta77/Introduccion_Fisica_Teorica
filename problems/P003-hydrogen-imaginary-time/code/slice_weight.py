"""
slice_weight.py -- the Kole-De Raedt slice action for one time slice.

The slice weight is w(x, x'; dtau) = rho0(x, x'; dtau) * exp(-I(x, x')), with
rho0 the free kernel (D = 1/2, atomic units) and

    I(x, x') = int_0^dtau du <V>_u ,

the potential averaged over the Brownian bridge from x to x' (P003.S02, S04).
With t = u/dtau = sin^2(phi/2) the bridge marginal at time u is Gaussian with
mean a_vec = (1-t) x + t x' and per-component variance sigma^2 = dtau t(1-t)
(2 D = 1), so b := sqrt(2) sigma = sqrt(dtau/2) sin(phi), and

    Coulomb  V = -1/r   : <V> = -erf(a/b)/a                      (S04, eq. B7)
                           I   = -(1/2) sqrt(2 dtau) int_0^pi dphi h(a/b),
                           h(z) = erf(z)/z,  h(0) = 2/sqrt(pi)
    Harmonic V = r^2/2  : <V> = (a^2 + 3 sigma^2)/2
                           I   = dtau int_0^pi dphi (sin(phi)/2) <V>

The phi integral is split at pi/2; each half uses n-point Gauss-Legendre, on a
single panel when the end bead is farther than 0.4 sqrt(D dtau) from the nucleus,
and otherwise on geometrically graded panels toward that end. The substitution
t = sin^2(phi/2) removes the 1/sqrt(t) end-point behaviour of the Coulomb
integrand when a bead sits on the nucleus. The quadrature error is measured in
check_slice_weight.py against adaptive quadrature (run 1 of that check, with a
single 32-point panel, failed near the nucleus; see check_slice_weight.run1.out).

Library versions: python 3.13, numpy 2.5.3, numba 0.68.1
"""
import math
import numpy as np
from numba import njit
from numpy.polynomial.legendre import leggauss

SQPI = math.sqrt(math.pi)
POT_COULOMB = 0
POT_HARMONIC = 1


def gl_rule(n):
    """n-point Gauss-Legendre nodes and weights on [-1, 1]."""
    x, w = leggauss(n)
    return x.copy(), w.copy()


@njit(cache=True)
def h(z):
    if z < 1e-4:
        z2 = z*z
        return (2.0/SQPI)*(1.0 - z2/3.0 + z2*z2/10.0)
    return math.erf(z)/z


@njit(cache=True)
def _coul_integrand(phi, x0, x1, x2, y0, y1, y2, L):
    s = math.sin(0.5*phi)
    t = s*s
    a0 = (1.0 - t)*x0 + t*y0
    a1 = (1.0 - t)*x1 + t*y1
    a2 = (1.0 - t)*x2 + t*y2
    a = math.sqrt(a0*a0 + a1*a1 + a2*a2)
    return h(a/(L*math.sin(phi)))


@njit(cache=True)
def _coul_half(x0, x1, x2, y0, y1, y2, L, rho, left, gx, gw):
    """Integral of h over [0, pi/2] (left) or [pi/2, pi] (right, mirrored).
    If rho = |end bead|/sqrt(D dtau) < 0.4, panels are graded geometrically
    toward the end point: [0, rho], [rho, 4 rho], ... , pi/2, where the integrand
    switches from ~phi/rho to 2/sqrt(pi) (S04, B7)."""
    half = 0.5*math.pi
    acc = 0.0
    lo = 0.0
    if rho < 0.4:
        hi = rho
    else:
        hi = half
    while True:
        c = 0.5*(hi - lo); m = 0.5*(hi + lo)
        for k in range(gx.shape[0]):
            p = m + c*gx[k]
            phi = p if left else math.pi - p
            acc += c*gw[k]*_coul_integrand(phi, x0, x1, x2, y0, y1, y2, L)
        if hi >= half:
            break
        lo = hi
        hi = min(4.0*hi, half)
    return acc


@njit(cache=True)
def slice_action(x0, x1, x2, y0, y1, y2, dtau, gx, gw, pot):
    """I(x, y) for one slice; x = (x0,x1,x2), y = (y0,y1,y2).
    gx, gw: Gauss-Legendre nodes and weights on [-1, 1] used on every panel."""
    if pot == POT_COULOMB:
        L = math.sqrt(0.5*dtau)          # sqrt(D dtau)
        rx = math.sqrt(x0*x0 + x1*x1 + x2*x2)/L
        ry = math.sqrt(y0*y0 + y1*y1 + y2*y2)/L
        acc = _coul_half(x0, x1, x2, y0, y1, y2, L, rx, True, gx, gw)
        acc += _coul_half(x0, x1, x2, y0, y1, y2, L, ry, False, gx, gw)
        return -0.5*math.sqrt(2.0*dtau)*acc
    else:
        acc = 0.0
        c = 0.5*math.pi
        for k in range(gx.shape[0]):
            phi = c*(gx[k] + 1.0)
            s = math.sin(0.5*phi)
            t = s*s
            a0 = (1.0 - t)*x0 + t*y0
            a1 = (1.0 - t)*x1 + t*y1
            a2 = (1.0 - t)*x2 + t*y2
            sig2 = dtau*t*(1.0 - t)
            v = 0.5*(a0*a0 + a1*a1 + a2*a2 + 3.0*sig2)
            acc += c*gw[k]*0.5*math.sin(phi)*v
        return dtau*acc


@njit(cache=True)
def slice_action_primitive(x0, x1, x2, y0, y1, y2, dtau, eta):
    """Primitive (symmetric Trotter) action dtau (V(x) + V(y))/2 with V = -1/max(r, eta)."""
    rx = max(math.sqrt(x0*x0 + x1*x1 + x2*x2), eta)
    ry = max(math.sqrt(y0*y0 + y1*y1 + y2*y2), eta)
    return -0.5*dtau*(1.0/rx + 1.0/ry)
