"""Priority (c) / F-d / Pass 6b: auditor's own deterministic computation of the sampler's
expectation values, by a route different from code/transfer.py.

Object: A_M = int Psi(x_0) prod_k w(x_k,x_{k+1}) Psi(x_M), w = rho0 exp(-I).
For spherical Psi only the s-wave of the slice operator matters.  On u(r) = r f(r):
   K0(r,r') = r r' int dOmega' w(x,x') = 2 pi (2 pi tau)^(-3/2) int_{|r-r'|}^{r+r'} ds s e^{-s^2/2tau} e^{-I(r,r',s)}
(integration variable s = |x - x'|, NOT the v = r r'(1-mu)/(D tau) variable of S04/transfer.py).
I(r,r',s): auditor's midpoint-in-theta rule (audit_common.I_mid), x.x' = (r^2 + r'^2 - s^2)/2.
s-integral: Gauss-Legendre in q = s^2 on [ (r-r')^2, min((r+r')^2, (r-r')^2 + 80 tau) ].
Radial grid: Gauss-Legendre panels graded geometrically toward r = 0 then uniform 0.2 to R = 30
(project: uniform 0.25 panels to R = 25, 12 nodes).
Marginals derived by the auditor:  end bead  P(x_0) ~ Psi(x_0) (T^M Psi)(x_0) -> density in r ~ u_0 u_M;
middle bead  P(x_{M/2}) ~ [(T^{M/2} Psi)(x)]^2 -> u_{M/2}^2   (T symmetric).
Outputs compared with results/predictions.json and the project's Table II numbers.
Run: python b_transfer.py   (a few minutes)"""
import sys, json, math, time
import numpy as np
from numba import njit, prange
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh
sys.path.insert(0, "/home/claude/audit_work/scripts")
from audit_common import I_mid

@njit(parallel=True, cache=False)
def kernel_matrix(r, tau, nq, qx, qw, ntheta):
    N = r.shape[0]
    K = np.zeros((N, N))
    pref = 2*math.pi*(2*math.pi*tau)**(-1.5)
    for i in prange(N):
        for j in range(i, N):
            d2 = (r[i] - r[j])**2
            if d2 > 80*tau:
                continue
            qlo = d2; qhi = min((r[i] + r[j])**2, d2 + 80*tau)
            c = 0.5*(qhi - qlo); m = 0.5*(qhi + qlo)
            acc = 0.0
            for k in range(nq):
                q = m + c*qx[k]
                xdot = 0.5*(r[i]*r[i] + r[j]*r[j] - q)
                I = I_mid(r[i], r[j], xdot, tau, ntheta)
                acc += c*qw[k]*0.5*math.exp(-q/(2*tau) - I)       # s ds = dq/2
            K[i, j] = pref*acc
            K[j, i] = K[i, j]
    return K

def grid(R=30.0, m=10, h=0.2):
    edges = [0.0] + list(np.geomspace(0.003, 0.2, 7)) + list(np.arange(0.4, R + 1e-9, h))
    edges = np.array(sorted(set(edges)))
    xg, wg = leggauss(m)
    lo, hi = edges[:-1, None], edges[1:, None]
    return (0.5*(hi - lo)*(xg + 1) + lo).ravel(), (0.5*(hi - lo)*wg).ravel()

def build(tau, nq=40, ntheta=256, **kw):
    r, w = grid(**kw)
    qx, qw = leggauss(nq)
    K = kernel_matrix(r, tau, nq, qx, qw, ntheta)
    sw = np.sqrt(w)
    return r, w, sw[:, None]*K*sw[None, :]

def averages(r, w, A, M, alpha):
    sw = np.sqrt(w)
    u0 = r*np.exp(-alpha*r); EL = -alpha**2/2 + (alpha - 1)/r
    v0 = sw*u0; v = v0.copy(); vs = [v0]
    for k in range(M):
        v = A @ v; v /= np.linalg.norm(v); vs.append(v)
    vM, vh = vs[M], vs[M//2]
    den = np.sum(v0*vM); pm = vh**2/np.sum(vh**2)
    return dict(E_mix=np.sum(v0*EL*vM)/den, r_end=np.sum(v0*r*vM)/den,
                r_mid=np.sum(pm*r), invr_mid=np.sum(pm/r), r2_mid=np.sum(pm*r*r))

def top(A):
    N = A.shape[0]
    return eigh(A, subset_by_index=[N-1, N-1])[0][0]

if __name__ == "__main__":
    pred = json.load(open("/home/claude/p003/results/predictions.json"))
    out = {}
    t0 = time.time()
    # (1) predicted run averages, auditor's route, two resolutions for the first
    for tau, runs in ((0.5, ["E1_a0.8_dt0.5", "E2_a1.2_dt0.5"]),
                      (0.125, ["E1_a0.8_dt0.125", "P_a0.8_dt0.125_T8", "R_a0.8_dt0.125_T32", "E2_a1.2_dt0.125"]),
                      (0.03125, ["E1_a0.8_dt0.03125"])):
        r, w, A = build(tau)
        for name in runs:
            alpha = 0.8 if "a0.8" in name else 1.2
            T = 32.0 if "T32" in name else (8.0 if "T8" in name else 16.0)
            M = int(round(T/tau)); M += M % 2
            a = averages(r, w, A, M, alpha)
            P = pred["runs"][name]
            print(f"{name:<22} M={M:<4} " + "  ".join(f"{q}: {a[q]:.8f} (proj {P[q]:.8f}, d={a[q]-P[q]:+.1e})"
                                                    for q in ("E_mix", "r_mid", "invr_mid")), flush=True)
            out[name] = {q: float(a[q]) for q in a}
        lam = top(A)
        print(f"   E_eig(tau={tau}) = {-math.log(lam)/tau:.10f}   [{time.time()-t0:.0f}s]", flush=True)
    # resolution check of the auditor's own route at tau = 1/2
    r, w, A = build(0.5, nq=60, ntheta=512, m=14, R=34.0, h=0.2)
    a = averages(r, w, A, 32, 0.8)
    print(f"resolution check tau=1/2 (nq 60, ntheta 512, m 14, R 34): E_mix {a['E_mix']:.10f} r_mid {a['r_mid']:.10f}"
          f"  E_eig {-math.log(top(A))/0.5:.10f}", flush=True)
    # (2) Table II numbers: E_eig and -d ln lambda0/dtau at tau = 0.05, 0.025
    for tau in (0.05, 0.025):
        lv = {}
        for f in (0.98, 1.0, 1.02):
            r, w, A = build(tau*f)
            lv[f] = math.log(top(A))
        Eeig = -lv[1.0]/tau; Etd = -(lv[1.02] - lv[0.98])/(0.04*tau)
        P = pred["tableII"][str(tau)]
        print(f"Table II tau={tau}: E_eig {Eeig:.8f} (proj {P['E_eig']:.8f})  E_td {Etd:.8f} (proj {P['E_td']:.8f})", flush=True)
        out[f"tableII_{tau}"] = dict(E_eig=Eeig, E_td=Etd)
    json.dump(out, open("/home/claude/audit_work/b_transfer.json", "w"), indent=1)
    print(f"done {time.time()-t0:.0f}s")
