"""
Deterministic predictions for the sampler: the slice operator on a radial grid.

Why this exists
---------------
A Monte Carlo average that comes out close to the exact hydrogen value does not show
that the sampler is right: at finite dtau the sampled distribution is not the exact
one. What the sampler must reproduce is the exact expectation value of the SAME
finite-dtau object. For a spherically symmetric Psi_T that object is fixed by the
s-wave part of the slice operator T (kernel w = rho0 e^{-I}), and its expectation
values can be computed without random numbers:

    u_0 = r Psi_T(r),   u_{k+1} = K_0 u_k          (u = r chi(r), radial s-wave)
    end-bead density     ~ u_0(r) u_M(r)    -> E_mix(M) = int u_0 E_L u_M / int u_0 u_M
    middle-bead density  ~ u_{M/2}(r)^2     -> pure moments, radial bin probabilities
    E_eig = -ln(lambda_0)/dtau              (top eigenvalue of T; S04, Table 1)

The radial kernel (S04, eq. C6) is

    K_0(r, r') = (4 pi D dtau)^(-1/2) exp(-(r - r')^2/(4 D dtau))
                 * int_0^{r r'/(D dtau)} dv exp(-v) exp(-I_V(r, r', v)),

where v parametrises the angle between x and x' and I_V is the slice action averaged
in the same way as in slice_action.py. It is discretised by the Nystrom method on
composite Gauss-Legendre panels; the symmetric matrix A = W^1/2 K W^1/2 acts on
v = W^1/2 u. The kernel code is S04's (assets/code/round-3/slice_kernel.py, audited
in S04), l = 0 only. For Coulomb, when the bridge stays far from the nucleus
(min(r, r')^2/(D dtau) - v_max >= 36), erf(a/b) = 1 to double precision and the
u-integral of -1/a is done in closed form (S04's far-field branch).

Independence from the sampler: different representation (radial kernel on a grid
versus beads in 3D), different quadrature of the action, no random numbers. Shared:
the formula E[-1/|Y|] = -erf(a/b)/a and the bridge variance.
Checks (tests/test_reference_solutions.py): S04's eigenvalues to 1e-9; the oscillator
closed forms (oscillator.py) to 1e-9; the predictions stored in results/predictions.json.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
from scipy.special import erf

from ..constants import D

SQRT_PI = np.sqrt(np.pi)


# ------------------------------------------------------------------ bridge averages
def erf_over_z(z):
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    small = z < 1e-4
    zs = z[small]
    out[small] = (2/SQRT_PI)*(1 - zs**2/3 + zs**4/10)
    zl = z[~small]
    out[~small] = erf(zl)/zl
    return out


class CoulombAverage:
    """E[V(Y)] for V = -q2/r and a Gaussian of mean distance a and b^2 = 2 sigma^2."""
    def __init__(self, q2=1.0):
        self.q2 = q2

    def __call__(self, a, b2):
        b = np.sqrt(b2)
        return -self.q2*erf_over_z(a/b)/b


class HarmonicAverage:
    """E[V(Y)] for V = k r^2 / 2: (k/2)(a^2 + 3 sigma^2) = (k/2)(a^2 + 1.5 b^2)."""
    def __init__(self, k=1.0):
        self.k = k

    def __call__(self, a, b2):
        return 0.5*self.k*(a**2 + 1.5*b2)


# ------------------------------------------------------------------ grid and kernels
def radial_grid(R, panel, m):
    """Nodes and weights of m-point Gauss-Legendre on uniform panels of [0, R]."""
    n_panels = int(round(R/panel))
    xg, wg = leggauss(m)
    edges = np.linspace(0.0, R, n_panels + 1)
    r = (0.5*(edges[1:, None] - edges[:-1, None])*(xg[None, :] + 1) + edges[:-1, None]).ravel()
    w = (0.5*(edges[1:, None] - edges[:-1, None])*wg[None, :]).ravel()
    return r, w


def radial_kernel_s_wave(r1, r2, average, tau, nphi=64, nv=48, vcut=46.0, chunk=1500):
    """K_0(r1, r2) for arrays of pairs (S04 radial_kernels, l = 0)."""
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
    if isinstance(average, CoulombAverage):
        far_all = np.minimum(r1, r2)**2/(D*tau) - np.minimum(vmax_all, vcut) >= 36.0
    for i0 in range(0, len(r1), chunk):
        a1 = r1[i0:i0 + chunk]; a2 = r2[i0:i0 + chunk]
        far = far_all[i0:i0 + chunk]
        vmax = vmax_all[i0:i0 + chunk]
        V = np.minimum(vmax, vcut)
        v = 0.5*V[:, None]*(xv[None, :] + 1)
        wv = 0.5*V[:, None]*wvg[None, :]
        I = np.empty_like(v)
        near = ~far
        if np.any(near):
            c = (1 - t)[None, :]*a1[near, None] + t[None, :]*a2[near, None]
            asq = c[:, :, None]**2 - b2[None, :, None]*v[near, None, :]
            a = np.sqrt(np.maximum(asq, 0.0))
            avg = average(a, np.broadcast_to(b2[None, :, None], a.shape))
            I[near] = tau*np.einsum('p,cpv->cv', wphi, avg)
        if np.any(far):
            S = (a1[far] + a2[far])[:, None]
            sd = np.sqrt((a1[far] - a2[far])[:, None]**2 + 4*D*tau*v[far])
            I[far] = -average.q2*tau*np.log1p(2*sd/(S - sd))/sd
        E = wv*np.exp(-v - I)
        g = pref*np.exp(-(a1 - a2)**2/(4*D*tau))
        out[i0:i0 + chunk] = g*np.sum(E, axis=1)
    return out


def free_kernel_s_wave(r1, r2, tau):
    """Free radial kernel for u = r chi with u(0) = 0 (image term)."""
    pref = 1.0/np.sqrt(4*np.pi*D*tau)
    return pref*(np.exp(-(r1 - r2)**2/(4*D*tau)) - np.exp(-(r1 + r2)**2/(4*D*tau)))


def build_operator(tau, R=25.0, panel=0.25, m=12, kind="coulomb", nphi=64, nv=48, eta=None,
                   ecut=34.0):
    """(r, w, A): grid, weights and the symmetric Nystrom matrix of the slice operator.

    kind = 'coulomb' (Kole-De Raedt), 'harmonic' (Kole-De Raedt, V = r^2/2) or
    'primitive' (free kernel times exp(-tau (V(r)+V(r'))/2), V = -1/max(r, eta)).
    Pairs with (r - r')^2/(4 D tau) > ecut are set to zero (kernel < e^-34)."""
    r, w = radial_grid(R, panel, m)
    N = len(r)
    I, J = np.triu_indices(N)
    keep = (r[I] - r[J])**2/(4*D*tau) <= ecut
    I = I[keep]; J = J[keep]
    if kind == "coulomb":
        K = radial_kernel_s_wave(r[I], r[J], CoulombAverage(1.0), tau, nphi, nv)
    elif kind == "harmonic":
        K = radial_kernel_s_wave(r[I], r[J], HarmonicAverage(1.0), tau, nphi, nv)
    elif kind == "primitive":
        V = -1.0/np.maximum(r, eta)
        K = free_kernel_s_wave(r[I], r[J], tau)*np.exp(-0.5*tau*(V[I] + V[J]))
    else:
        raise ValueError(kind)
    sw = np.sqrt(w)
    A = np.zeros((N, N))
    A[I, J] = sw[I]*K*sw[J]
    A[J, I] = A[I, J]
    return r, w, A


def top_eigenpairs(A, k=1):
    """The k largest eigenvalues (descending) and their eigenvectors."""
    N = A.shape[0]
    values, vectors = eigh(A, subset_by_index=[N - k, N - 1])
    return values[::-1], vectors[:, ::-1]


# ------------------------------------------------------------------ predictions
def predict(r, w, A, tau, n_slices, u_trial, local_energy, bin_edges):
    """Exact expectation values of the sampler at (tau, n_slices) for u_trial = r Psi_T.

    bin_edges must coincide with panel edges so that bin probabilities are exact
    quadratures. Returns a dict with, at finite M:
        E_mix, r_end (mixed), r_mid, invr_mid, r2_mid, P_mid (bin probabilities)
    and the same at M -> infinity (suffix _inf, from the top eigenvector), plus E_eig."""
    sw = np.sqrt(w)
    v0 = sw*u_trial
    v = v0.copy()
    history = [v0]
    for _ in range(n_slices):
        v = A @ v
        v = v/np.linalg.norm(v)            # normalisation drops out of every ratio below
        history.append(v)
    v_end, v_half = history[n_slices], history[n_slices//2]
    out = {}
    overlap = np.sum(v0*v_end)
    out["E_mix"] = float(np.sum(v0*local_energy*v_end)/overlap)
    out["r_end"] = float(np.sum(v0*r*v_end)/overlap)
    p_mid = v_half**2/np.sum(v_half**2)                # middle-bead probability per node
    out["r_mid"] = float(np.sum(p_mid*r))
    out["invr_mid"] = float(np.sum(p_mid/r))
    out["r2_mid"] = float(np.sum(p_mid*r**2))
    which_bin = np.digitize(r, bin_edges) - 1
    n_bins = len(bin_edges) - 1
    out["P_mid"] = np.array([p_mid[which_bin == b].sum() for b in range(n_bins)])
    lam, vec = top_eigenpairs(A, 1)
    phi0 = vec[:, 0]*np.sign(np.sum(vec[:, 0]))
    out["E_eig"] = float(-np.log(lam[0])/tau)
    d = np.sum(v0*phi0)
    out["E_mix_inf"] = float(np.sum(v0*local_energy*phi0)/d)
    out["r_end_inf"] = float(np.sum(v0*r*phi0)/d)
    p0 = phi0**2
    out["r_mid_inf"] = float(np.sum(p0*r))
    out["invr_mid_inf"] = float(np.sum(p0/r))
    out["r2_mid_inf"] = float(np.sum(p0*r**2))
    out["P_mid_inf"] = np.array([p0[which_bin == b].sum() for b in range(n_bins)])
    return out


def hydrogen_predictions(tau, T, alpha, R=25.0, panel=0.25, m=12, r_max=10.0, bin_width=0.25):
    """Predictions for a hydrogen run with Psi_T = exp(-alpha r), histogram bins of
    `bin_width` on [0, r_max] plus one overflow bin (the sampler's convention)."""
    r, w, A = build_operator(tau, R=R, panel=panel, m=m)
    M = int(round(T/tau)); M += M % 2
    u_trial = r*np.exp(-alpha*r)
    E_L = -alpha**2/2 + (alpha - 1)/r
    edges = np.concatenate([np.arange(0.0, r_max + 1e-9, bin_width), [R]])
    return predict(r, w, A, tau, M, u_trial, E_L, edges)


# ------------------------------------------------------------------ primitive control
def primitive_operator(tau, eta, R=25.0, m=12):
    """(r, w, A) for the primitive weight with cutoff eta, on panels graded
    geometrically from eta/50 up to 0.25 (then uniform 0.25), with a panel edge at
    eta so the kink of V = -1/max(r, eta) is resolved."""
    graded = list(np.geomspace(eta/50, 0.25, int(np.ceil(np.log(0.25/(eta/50))/np.log(2))) + 1))
    edges = np.array(sorted(set([0.0] + graded + list(np.arange(0.5, R + 1e-9, 0.25)) + [eta])))
    xg, wg = leggauss(m)
    lo = edges[:-1, None]; hi = edges[1:, None]
    r = (0.5*(hi - lo)*(xg[None, :] + 1) + lo).ravel()
    w = (0.5*(hi - lo)*wg[None, :]).ravel()
    V = -1.0/np.maximum(r, eta)
    K = free_kernel_s_wave(r[:, None], r[None, :], tau)*np.exp(-0.5*tau*(V[:, None] + V[None, :]))
    sw = np.sqrt(w)
    return r, w, sw[:, None]*K*sw[None, :]
