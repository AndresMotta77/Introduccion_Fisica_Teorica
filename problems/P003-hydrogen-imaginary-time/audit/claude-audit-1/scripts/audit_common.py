"""Auditor's own helpers (independent of the project code).
Atomic units, H = -1/2 lap + V, D = 1/2: free kernel variance tau per component;
Brownian bridge from x to y over [0, tau]: variance u (tau - u)/tau per component."""
import math
import numpy as np
from numba import njit, prange
from scipy.integrate import quad
from scipy.special import erf

PROJ_CODE = "/home/claude/audit_work/p003copy/code"   # byte-identical copy of p003/code


def I_quad_u(x, y, tau):
    """Auditor's reference: -int_0^tau du E|Y_u|^-1 with the Gaussian charge-cloud formula,
    E|Y|^-1 = erf(|m|/(sqrt2 sigma))/|m|, sigma^2 = u(tau-u)/tau.  Direct adaptive quad in u,
    with the end-point singular behaviour handled by splitting the interval."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    def f(u):
        t = u/tau
        m = np.linalg.norm((1 - t)*x + t*y)
        s2 = u*(tau - u)/tau
        if s2 <= 0:
            return 1.0/m
        b = math.sqrt(2*s2)
        z = m/b
        return (2/math.sqrt(math.pi))/b if z < 1e-8 else math.erf(z)/m
    pts = [tau*1e-6, tau*1e-4, tau*1e-2, 0.5*tau, tau*(1-1e-2), tau*(1-1e-4), tau*(1-1e-6)]
    edges = [0.0] + pts + [tau]
    tot = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        tot += quad(f, a, b, epsabs=1e-14, epsrel=1e-12, limit=400)[0]
    return -tot


@njit(cache=False)
def _hz(z):
    if z < 1e-6:
        return 2.0/math.sqrt(math.pi)
    return math.erf(z)/z


@njit(cache=False)
def I_mid(r1, r2, xdot, tau, ntheta):
    """Auditor's slice action from radial data: |x|=r1, |y|=r2, x.y = xdot.
    t = (1-cos th)/2, midpoint rule in theta (Gauss-Chebyshev in t), ntheta nodes.
    I = -tau int_0^1 dt erf(|m|/b)/|m| with b^2 = 2 tau t(1-t);  dt/b = dth/sqrt(2 tau)."""
    acc = 0.0
    h = math.pi/ntheta
    for k in range(ntheta):
        th = (k + 0.5)*h
        t = 0.5*(1.0 - math.cos(th))
        m2 = (1-t)*(1-t)*r1*r1 + t*t*r2*r2 + 2*t*(1-t)*xdot
        if m2 < 0.0:
            m2 = 0.0
        b = math.sqrt(2*tau)*0.5*math.sin(th)
        acc += _hz(math.sqrt(m2)/b)
    return -tau/math.sqrt(2*tau)*acc*h
