"""
Independent radial reference for the hydrogen 1s state.

Solves -(1/2) u'' - u/r = E u with u(0) = u(R) = 0 by second-order central
differences on a uniform grid (a symmetric tridiagonal eigenproblem), for
h, h/2, h/4, h/8, and removes the h^2 and h^4 errors by Richardson extrapolation.
Nothing about the exact solution is used; it is compared only in the tests.
Returns E_1s, <r>, <1/r>, <r^2> and the radial probability in the sampler's bins.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal


def solve_grid(N, R=40.0, bin_edges=None):
    """Lowest s state on N intervals of [0, R]: (E, moments dict, bin probabilities)."""
    h = R/N
    r = h*np.arange(1, N)
    diagonal = 1.0/h**2 - 1.0/r
    off_diagonal = -0.5/h**2*np.ones(N - 2)
    E, U = eigh_tridiagonal(diagonal, off_diagonal, select="i", select_range=(0, 0))
    u = U[:, 0]*np.sign(U[:, 0].sum())
    norm = np.sum(u**2)*h
    p = u**2*h/norm
    moments = dict(r=np.sum(p*r), invr=np.sum(p/r), r2=np.sum(p*r**2))
    P = None
    if bin_edges is not None:
        cdf = np.concatenate([[0.0], np.cumsum(0.5*(np.concatenate([[0.0], u[:-1]**2]) + u**2)*h)])/norm
        P = np.diff(np.interp(bin_edges, np.concatenate([[0.0], r]), cdf))
    return E[0], moments, P


def richardson(values):
    """Two Richardson levels for an error series in h^2, h^4 (values at h, h/2, h/4, h/8)."""
    level1 = [(4*values[i + 1] - values[i])/3 for i in range(len(values) - 1)]
    level2 = [(16*level1[i + 1] - level1[i])/15 for i in range(len(level1) - 1)]
    return level2[-1]


def hydrogen_1s(R=40.0, N0=2000, bin_edges=None):
    """Extrapolated E_1s, <r>, <1/r>, <r^2> (and bin probabilities if bin_edges given)."""
    runs = [solve_grid(N0*2**k, R, bin_edges) for k in range(4)]
    out = dict(E=richardson([x[0] for x in runs]))
    for key in ("r", "invr", "r2"):
        out[key] = richardson([x[1][key] for x in runs])
    if bin_edges is not None:
        out["P_bin"] = richardson([x[2] for x in runs])
    return out
