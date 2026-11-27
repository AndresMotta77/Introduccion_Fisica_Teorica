"""
transfer.py -- deterministic predictions for the Monte Carlo runs.

The sampler (pigs.py) draws open paths x_0, ..., x_M with weight
    Psi_T(x_0) prod_k w(x_k, x_{k+1}; dtau) Psi_T(x_M).
For a spherically symmetric Psi_T every average it measures is fixed by the s-wave
part of the slice operator T with kernel w. On u = r chi(r) that operator has the
radial kernel K_0(r, r') of S04 (eq. C6):
    K_0(r,r') = (4 pi D dtau)^(-1/2) exp(-(r-r')^2/(4 D dtau))
                * int_0^{r r'/(D dtau)} dv exp(-v) exp(-I_V(r, r', v)).
Discretised by Nystrom on composite Gauss-Legendre panels (A = W^1/2 K W^1/2), so
that with u_0 = r Psi_T(r) and u_{k+1} = K u_k:
    end bead      density  prop. to u_0(r) u_M(r)      -> mixed estimators
    middle bead   density  prop. to u_{M/2}(r)^2       -> pure estimators
    E_mix(M)  = int u_0 E_L u_M dr / int u_0 u_M dr
    E_eig     = -ln(lambda_0)/dtau                     (S04, Table 1)
The kernel code (radial_kernels below) is copied from
S04-coulomb-slice-weight/assets/code/round-3/slice_kernel.py, l = 0 only, which
was audited in S04 (ACCEPT) and reproduced S04's eigenvalues to 1e-12.

Independence from the sampler: different representation (radial Legendre kernel
on a grid versus 3D beads), different quadrature of I_V, no random numbers. Shared:
the formula <V> = -erf(a/b)/a and the bridge variance.

Also: the primitive kernel with a cutoff, K_0 free * exp(-dtau (V(r)+V(r'))/2),
V = -1/max(r, eta), for control (c); and closed forms for the oscillator, control (a).

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1
"""
import numpy as np
from scipy.special import erf, eval_legendre
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss

D = 0.5
SQPI = np.sqrt(np.pi)


def h(z):
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    small = z < 1e-4
    zs = z[small]
    out[small] = (2/SQPI)*(1 - zs**2/3 + zs**4/10)
    zl = z[~small]
    out[~small] = erf(zl)/zl
    return out


class Coulomb:
    def __init__(self, q2=1.0):
        self.q2 = q2

    def avg(self, a, b2):
        b = np.sqrt(b2)
        return -self.q2*h(a/b)/b


class Harmonic:
    def __init__(self, k=1.0):
        self.k = k

    def avg(self, a, b2):
        return 0.5*self.k*(a**2 + 1.5*b2)


def radial_grid(R, panel, m):
    npan = int(round(R/panel))
    xg, wg = leggauss(m)
    edges = np.linspace(0.0, R, npan + 1)
    r = (0.5*(edges[1:, None] - edges[:-1, None])*(xg[None, :] + 1) + edges[:-1, None]).ravel()
    w = (0.5*(edges[1:, None] - edges[:-1, None])*wg[None, :]).ravel()
    return r, w


def radial_kernel0(r1, r2, pot, tau, nphi=64, nv=48, vcut=46.0, chunk=1500):
    """S04 radial_kernels, l = 0 (far-field closed form kept for Coulomb)."""
    xf, wf = leggauss(nphi)
    phi = 0.5*np.pi*(xf + 1)
    wphi = 0.5*np.pi*wf*np.sin(phi)/2
    t = np.sin(phi/2)**2
    b2 = 4*D*tau*t*(1 - t)
    xv, wvg = leggauss(nv)
    pref = 1.0/np.sqrt(4*np.pi*D*tau)
    out = np.empty(len(r1))
    r1 = np.asarray(r1, float); r2 = np.asarray(r2, float)
    vmax_all = r1*r2/(D*tau)
    far_all = np.zeros(len(r1), bool)
    if isinstance(pot, Coulomb):
        far_all = np.minimum(r1, r2)**2/(D*tau) - np.minimum(vmax_all, vcut) >= 36.0
    for i0 in range(0, len(r1), chunk):
        a1 = r1[i0:i0 + chunk]; a2 = r2[i0:i0 + chunk]
        far = far_all[i0:i0 + chunk]
        vmax = vmax_all[i0:i0 + chunk]
        V = np.minimum(vmax, vcut)
        v = 0.5*V[:, None]*(xv[None, :] + 1)
        wv = 0.5*V[:, None]*wvg[None, :]
        I = np.empty_like(v)
        nr = ~far
        if np.any(nr):
            c = (1 - t)[None, :]*a1[nr, None] + t[None, :]*a2[nr, None]
            asq = c[:, :, None]**2 - b2[None, :, None]*v[nr, None, :]
            a = np.sqrt(np.maximum(asq, 0.0))
            avgV = pot.avg(a, np.broadcast_to(b2[None, :, None], a.shape))
            I[nr] = tau*np.einsum('p,cpv->cv', wphi, avgV)
        if np.any(far):
            S = (a1[far] + a2[far])[:, None]
            sd = np.sqrt((a1[far] - a2[far])[:, None]**2 + 4*D*tau*v[far])
            I[far] = -pot.q2*tau*np.log1p(2*sd/(S - sd))/sd
        E = wv*np.exp(-v - I)
        g = pref*np.exp(-(a1 - a2)**2/(4*D*tau))
        out[i0:i0 + chunk] = g*np.sum(E, axis=1)
    return out


def free_kernel0(r1, r2, tau):
    pref = 1.0/np.sqrt(4*np.pi*D*tau)
    return pref*(np.exp(-(r1 - r2)**2/(4*D*tau)) - np.exp(-(r1 + r2)**2/(4*D*tau)))


def build(tau, R=25.0, panel=0.25, m=12, kind="coulomb", nphi=64, nv=48, eta=None,
          ecut=34.0):
    """Symmetric Nystrom matrix A for K_0. kind in {'coulomb','harmonic','primitive'}."""
    r, w = radial_grid(R, panel, m)
    N = len(r)
    I, J = np.triu_indices(N)
    keep = (r[I] - r[J])**2/(4*D*tau) <= ecut
    I = I[keep]; J = J[keep]
    if kind == "coulomb":
        K = radial_kernel0(r[I], r[J], Coulomb(1.0), tau, nphi, nv)
    elif kind == "harmonic":
        K = radial_kernel0(r[I], r[J], Harmonic(1.0), tau, nphi, nv)
    elif kind == "primitive":
        V = -1.0/np.maximum(r, eta)
        K = free_kernel0(r[I], r[J], tau)*np.exp(-0.5*tau*(V[I] + V[J]))
    sw = np.sqrt(w)
    A = np.zeros((N, N))
    A[I, J] = sw[I]*K*sw[J]
    A[J, I] = A[I, J]
    return r, w, A


def top_eig(A, k=1):
    N = A.shape[0]
    ev, vec = eigh(A, subset_by_index=[N - k, N - 1])
    return ev[::-1], vec[:, ::-1]


def predictions(r, w, A, tau, M, uT, EL, bins, rmax_mid=None):
    """Exact averages of the sampler at (tau, M) for trial u_T = r Psi_T (on nodes).
    bins: histogram edges, aligned with panel edges.
    Returns dict with E_mix, end-bead <r>, middle-bead <r>, <1/r>, <r^2> and bin
    probabilities of the middle bead, plus the same quantities at M -> infinity
    from the top eigenvector."""
    sw = np.sqrt(w)
    v0 = sw*uT
    vs = [v0]
    v = v0.copy()
    norms = 0.0
    for k in range(M):
        v = A @ v
        nv_ = np.linalg.norm(v)
        v = v/nv_
        vs.append(v)
    vM = vs[M]; vh = vs[M//2]
    out = {}
    den = np.sum(v0*vM)
    out["E_mix"] = float(np.sum(v0*EL*vM)/den)
    out["r_end"] = float(np.sum(v0*r*vM)/den)
    pm = vh**2/np.sum(vh**2)            # middle-bead probability per node
    out["r_mid"] = float(np.sum(pm*r))
    out["invr_mid"] = float(np.sum(pm/r))
    out["r2_mid"] = float(np.sum(pm*r**2))
    idx = np.digitize(r, bins) - 1
    P = np.array([pm[idx == b].sum() for b in range(len(bins) - 1)])
    out["P_mid"] = P
    lam, vec = top_eig(A, 1)
    phi = vec[:, 0]*np.sign(np.sum(vec[:, 0]))
    out["E_eig"] = float(-np.log(lam[0])/tau)
    d = np.sum(v0*phi)
    out["E_mix_inf"] = float(np.sum(v0*EL*phi)/d)
    p0 = phi**2
    out["r_mid_inf"] = float(np.sum(p0*r))
    out["invr_mid_inf"] = float(np.sum(p0/r))
    out["r2_mid_inf"] = float(np.sum(p0*r**2))
    out["r_end_inf"] = float(np.sum(v0*r*phi)/d)
    out["P_mid_inf"] = np.array([p0[idx == b].sum() for b in range(len(bins) - 1)])
    return out


# ---------------------------------------------------------------- oscillator
def osc_gamma(tau, a, M):
    """1D oscillator (k = 1): Gaussian exponent after M applications of S03's slice
    kernel w = (2 pi tau)^(-1/2) exp[-(x-x')^2/2tau - tau(x^2+xx'+x'^2)/6 - tau^2/12]
    to exp(-a x^2/2):  gamma_{k+1} = c - B^2/(c + gamma_k), c = 1/tau + tau/3,
    B = 1/tau - tau/6. Fixed point kappa = sqrt(1 + tau^2/12)."""
    c = 1/tau + tau/3
    B = 1/tau - tau/6
    g = a
    gs = [g]
    for _ in range(M):
        g = c - B**2/(c + g)
        gs.append(g)
    return np.array(gs)


def osc_predictions(tau, a, M):
    """3D oscillator, trial exp(-a r^2/2): E_L = 3a/2 + (1-a^2) r^2/2."""
    gs = osc_gamma(tau, a, M)
    gM = gs[M]; gh = gs[M//2]
    kap = np.sqrt(1 + tau**2/12)
    return {
        "E_mix": 3*(a/2 + (1 - a**2)/(2*(a + gM))),
        "E_mix_inf": 3*(a/2 + (1 - a**2)/(2*(a + kap))),
        "r2_mid": 3/(2*gh),
        "r2_mid_inf": 3/(2*kap),
        "E_eig": 3*(tau/12 + np.log(kap + tau/2)/tau),     # S03: -ln(lambda_0)/tau, times 3
    }
