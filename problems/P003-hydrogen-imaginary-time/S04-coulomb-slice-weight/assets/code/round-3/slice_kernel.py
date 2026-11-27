"""
slice_kernel.py -- the code UNDER TEST for P003.S04 (parts (b) and (c)).

Everything here implements formulas derived in the answer:
  (B7)  I_V(x,x') = -(q^2/2) sqrt(tau/D) * int_0^pi dphi h(z(phi)),
        z(phi) = |cos^2(phi/2) x + sin^2(phi/2) x'| / (sqrt(D tau) sin phi),
        h(z) = erf(z)/z,  h(0) = 2/sqrt(pi).
  (B13) diagonal closed form.
  (B16) classical (straight-line) form.
  (C6)  radial kernel K_l(r,r') via the variable v.
The check scripts compare these against computations that start from the
problem statement.

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
"""
import numpy as np
from scipy.special import erf, erfc, eval_legendre
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss

SQPI = np.sqrt(np.pi)


def h(z):
    """erf(z)/z for z >= 0, with the removable singularity at z = 0."""
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    small = z < 1e-4
    zs = z[small]
    out[small] = (2/SQPI)*(1 - zs**2/3 + zs**4/10)   # truncation error < z^6/21 < 1e-25
    zl = z[~small]
    out[~small] = erf(zl)/zl
    return out


# ------------------------------------------------------------------ part (b)
def _z_of_phi(phi, x, xp, D, tau):
    c2 = np.cos(phi/2)**2
    s2 = np.sin(phi/2)**2
    y0 = c2*np.asarray(x, float) + s2*np.asarray(xp, float)
    return np.linalg.norm(y0)/(np.sqrt(D*tau)*np.sin(phi))


def I_coulomb_quad(x, xp, D, q2, tau, epsabs=1e-15, epsrel=1e-13):
    """(B7) evaluated by adaptive quadrature in phi.
    Break points at phi ~ |x|/sqrt(D tau) and pi - |x'|/sqrt(D tau) (times 0.1, 1, 10),
    where h(z) switches from 2/sqrt(pi) to 1/z near the end points.  Added after
    check_b run 1, in which quad missed this feature for |x|/sqrt(D tau) = 1e-5."""
    f = lambda phi: float(h(np.array([_z_of_phi(phi, x, xp, D, tau)]))[0])
    L = np.sqrt(D*tau)
    fx = np.linalg.norm(x)/L; fxp = np.linalg.norm(xp)/L
    pts = set()
    for c in (0.1, 1.0, 10.0):
        if 0 < c*fx < 1.0:
            pts.add(c*fx)
        if 0 < c*fxp < 1.0:
            pts.add(np.pi - c*fxp)
    pts = sorted(pts)
    val = quad(f, 0.0, np.pi, epsabs=epsabs, epsrel=epsrel, limit=500,
               points=pts if pts else None)[0]
    return -0.5*q2*np.sqrt(tau/D)*val


def I_coulomb_gl(x, xp, D, q2, tau, nphi=200):
    """(B7) evaluated by nphi-point Gauss-Legendre in phi."""
    xg, wg = leggauss(nphi)
    phi = 0.5*np.pi*(xg + 1)
    w = 0.5*np.pi*wg
    x = np.asarray(x, float); xp = np.asarray(xp, float)
    y0 = np.cos(phi/2)[:, None]**2*x + np.sin(phi/2)[:, None]**2*xp
    z = np.linalg.norm(y0, axis=1)/(np.sqrt(D*tau)*np.sin(phi))
    return -0.5*q2*np.sqrt(tau/D)*np.sum(w*h(z))


def I_diag_closed(r, D, q2, tau):
    """(B13): I_V(x,x) for |x| = r > 0."""
    rho = r/np.sqrt(D*tau)
    F = 1 - np.exp(-rho**2) + SQPI*rho*erfc(rho)
    return -q2*tau*F/r


def I_classical(x, xp, D, q2, tau):
    """(B16): -q^2 tau int_0^1 dt / |x + t (x'-x)|, closed form."""
    p = np.linalg.norm(x); pp = np.linalg.norm(xp)
    d = np.linalg.norm(np.asarray(xp, float) - np.asarray(x, float))
    if d == 0:
        return -q2*tau/p
    return -q2*tau*np.log((p + pp + d)/(p + pp - d))/d


# ------------------------------------------------------------------ part (c)
class Coulomb:
    """Gaussian average <V> for V = -q2/|y|: -q2 erf(a/b)/a, with b^2 = 2 sigma^2."""
    def __init__(self, q2=1.0):
        self.q2 = q2

    def avg(self, a, b2):
        b = np.sqrt(b2)
        return -self.q2*h(a/b)/b


class Harmonic:
    """Gaussian average <V> for V = (k/2)|y|^2: (k/2)(a^2 + 3 sigma^2), 3 sigma^2 = 1.5 b^2."""
    def __init__(self, k=1.0):
        self.k = k

    def avg(self, a, b2):
        return 0.5*self.k*(a**2 + 1.5*b2)


def radial_grid(R, panel, m):
    """Composite m-point Gauss-Legendre on [0, R] with panels of length `panel`."""
    npan = int(round(R/panel))
    xg, wg = leggauss(m)
    edges = np.linspace(0.0, R, npan + 1)
    r = (0.5*(edges[1:, None] - edges[:-1, None])*(xg[None, :] + 1) + edges[:-1, None]).ravel()
    w = (0.5*(edges[1:, None] - edges[:-1, None])*wg[None, :]).ravel()
    return r, w


def radial_kernels(r1, r2, pot, D, tau, ls=(0, 1, 2), nphi=64, nv=48,
                   vcut=46.0, chunk=1500, far_closed_form=True):
    """
    (C6): K_l(r,r') = (4 pi D tau)^(-1/2) exp(-(r-r')^2/(4 D tau))
                      * int_0^{r r'/(D tau)} dv exp(-v) P_l(1 - 2 D tau v/(r r')) exp(-I_V)
    with I_V = tau * int_0^pi dphi (sin phi / 2) <V>(a, b),
         t = sin^2(phi/2),  b^2 = 4 D tau t (1-t),
         a^2 = ((1-t) r + t r')^2 - b^2 v.
    r1, r2: 1D arrays of equal length (pairs).  Returns dict l -> array.

    Far-field path (Coulomb only, far_closed_form=True): if
        min(r,r')^2/(D tau) - V >= 36,  V = min(r r'/(D tau), vcut),
    then a(t)/b(t) >= 6 for all t and all v in [0, V] (because
    a^2/b^2 = c^2/b^2 - v, c >= min(r,r'), b^2 <= D tau), and
    a^2 >= min(r,r')^2 - D tau V >= 36 D tau, so as in (B17)
    |I_V - I_cl| <= q^2 tau erfc(6)/(6 sqrt(D tau)) ~ 3.6e-18 q^2 tau/sqrt(D tau).
    (Round 2: docstring corrected; round 1 had min(r,r') in the denominator,
    which is not a lower bound for a.  No change to executable code.)
    There I_V is replaced by the closed form (B16) with |x-x'| = s,
        s^2 = (r-r')^2 + 4 D tau v,  I_cl = -q^2 tau log1p(2 s/(r+r'-s))/s.
    """
    xf, wf = leggauss(nphi)
    phi = 0.5*np.pi*(xf + 1)
    wphi = 0.5*np.pi*wf*np.sin(phi)/2           # includes dt = (sin phi / 2) dphi
    t = np.sin(phi/2)**2
    b2 = 4*D*tau*t*(1 - t)
    xv, wvg = leggauss(nv)
    pref = 1.0/np.sqrt(4*np.pi*D*tau)
    out = {l: np.empty(len(r1)) for l in ls}
    r1 = np.asarray(r1, float); r2 = np.asarray(r2, float)
    vmax_all = r1*r2/(D*tau)
    far_all = np.zeros(len(r1), bool)
    if far_closed_form and isinstance(pot, Coulomb):
        far_all = np.minimum(r1, r2)**2/(D*tau) - np.minimum(vmax_all, vcut) >= 36.0
    for i0 in range(0, len(r1), chunk):
        a1 = r1[i0:i0 + chunk]; a2 = r2[i0:i0 + chunk]
        far = far_all[i0:i0 + chunk]
        vmax = vmax_all[i0:i0 + chunk]
        V = np.minimum(vmax, vcut)
        v = 0.5*V[:, None]*(xv[None, :] + 1)                 # (C, nv)
        wv = 0.5*V[:, None]*wvg[None, :]
        I = np.empty_like(v)
        nr = ~far
        if np.any(nr):
            c = (1 - t)[None, :]*a1[nr, None] + t[None, :]*a2[nr, None]      # (Cn, nphi)
            asq = c[:, :, None]**2 - b2[None, :, None]*v[nr, None, :]        # (Cn, nphi, nv)
            a = np.sqrt(np.maximum(asq, 0.0))
            avgV = pot.avg(a, np.broadcast_to(b2[None, :, None], a.shape))
            I[nr] = tau*np.einsum('p,cpv->cv', wphi, avgV)
        if np.any(far):
            S = (a1[far] + a2[far])[:, None]
            sd = np.sqrt((a1[far] - a2[far])[:, None]**2 + 4*D*tau*v[far])
            I[far] = -pot.q2*tau*np.log1p(2*sd/(S - sd))/sd
        E = wv*np.exp(-v - I)
        mu = 1 - 2*D*tau*v/(a1*a2)[:, None]
        g = pref*np.exp(-(a1 - a2)**2/(4*D*tau))
        for l in ls:
            out[l][i0:i0 + chunk] = g*np.sum(E*eval_legendre(l, mu), axis=1)
    return out


def build_matrices(R, panel, m, pot, D, tau, ls=(0, 1, 2), nphi=64, nv=48,
                   ecut=40.0, vcut=46.0):
    """Symmetric Nystrom matrices A_l = W^(1/2) K_l W^(1/2) on the composite grid.
    Pairs with (r-r')^2/(4 D tau) > ecut are set to zero (kernel < e^-ecut * prefactor)."""
    r, w = radial_grid(R, panel, m)
    N = len(r)
    I, J = np.triu_indices(N)
    keep = (r[I] - r[J])**2/(4*D*tau) <= ecut
    I = I[keep]; J = J[keep]
    K = radial_kernels(r[I], r[J], pot, D, tau, ls=ls, nphi=nphi, nv=nv, vcut=vcut)
    sw = np.sqrt(w)
    mats = {}
    for l in ls:
        A = np.zeros((N, N))
        A[I, J] = sw[I]*K[l]*sw[J]
        A[J, I] = A[I, J]
        mats[l] = A
    return r, w, mats, len(I)
