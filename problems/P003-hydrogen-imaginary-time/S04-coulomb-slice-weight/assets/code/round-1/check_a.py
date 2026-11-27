"""
check_a.py -- checks for part (a) of P003.S04.

Claim under test (eq. (A5)-(A7) of the answer):
  rho0(x,y;u) rho0(y,x';tau-u) / rho0(x,x';tau) = N(y; m(u), sigma2(u) * 1_3),
  m(u)      = ((tau-u) x + u x') / tau,
  sigma2(u) = 2 D u (tau-u) / tau.

Three independent checks:
  A1  symbolic: the completing-the-square identity of the exponent and of the
      prefactor (tests algebra only).
  A2  quadrature: normalisation, mean and variance of the 1D factor computed by
      adaptive quadrature of the RAW product of free kernels (no completed
      square used), at random parameters and near u -> 0, u -> tau.
  A3  sampled paths: free Brownian paths (Gaussian increments of variance
      2 D dt per component, i.e. the definition of rho0) started at x, weighted
      by rho0(W(u), x'; tau-u) (Markov property); weighted mean and full 3x3
      covariance compared to m(u), sigma2(u) * 1 with statistical error bars.

Library versions used: python 3.13.18, numpy 2.5.3, scipy 1.18.1, sympy 1.14.0
Seed: 20261113.  Run (from this directory):  python3 check_a.py
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad

rng = np.random.default_rng(20261113)

# ---------------------------------------------------------------- A1 symbolic
print("=== A1: symbolic completing-the-square (one Cartesian component) ===")
x, xp, y, u, s, D = sp.symbols('x xp y u s D')   # no assumptions declared
tau = u + s
m = (s*x + u*xp)/tau
sig2 = 2*D*u*s/tau
lhs = -(x - y)**2/(4*D*u) - (y - xp)**2/(4*D*s)
rhs = -(y - m)**2/(2*sig2) - (x - xp)**2/(4*D*tau)
diff = sp.cancel(sp.together(lhs - rhs))
print("exponent identity: cancel(lhs - rhs) =", diff)
# prefactor (one component): (4 pi D u)^(-1/2) (4 pi D s)^(-1/2) / (4 pi D tau)^(-1/2)
# compare squares to avoid any branch choice for the square root
pref_sq = (4*sp.pi*D*tau)/((4*sp.pi*D*u)*(4*sp.pi*D*s))
target_sq = 1/(2*sp.pi*sig2)
print("prefactor^2 identity: cancel(pref^2 - 1/(2 pi sigma2)) =",
      sp.cancel(pref_sq - target_sq))
# a deliberately wrong variance must NOT pass (shows the test can fail)
wrong = -(y - m)**2/(2*(D*u*s/tau)) - (x - xp)**2/(4*D*tau)
print("control with wrong sigma2 = D u s/tau: cancel(lhs - wrong) == 0 ?",
      sp.cancel(sp.together(lhs - wrong)) == 0)

# ---------------------------------------------------------------- A2 quadrature
print("\n=== A2: quadrature of the raw 1D product (rel tol 1e-8) ===")
def p0(a, b, t, D):
    """1D free kernel (4 pi D t)^(-1/2) exp(-(a-b)^2/(4 D t))."""
    return np.exp(-(a - b)**2/(4*D*t))/np.sqrt(4*np.pi*D*t)

def moments_1d(xa, xb, uu, tt, D):
    f = lambda yy: p0(xa, yy, uu, D)*p0(yy, xb, tt - uu, D)
    lo = min(xa, xb) - 40*np.sqrt(D*tt)
    hi = max(xa, xb) + 40*np.sqrt(D*tt)
    # Break points from the problem data only: the two kernel centres and
    # multiples of the widths sqrt(2 D u), sqrt(2 D (tau-u)) of the two INDIVIDUAL
    # free kernels.  (Run 1 used only {xa, xb}; adaptive quad then missed half of
    # the peak at u/tau = 1e-6 and 1 - 1e-6.  This is a change to the check.)
    w1 = np.sqrt(2*D*uu); w2 = np.sqrt(2*D*(tt - uu))
    pts = sorted({xa, xb} | {xa + j*w1 for j in (-8, -4, -2, -1, 1, 2, 4, 8)}
                          | {xb + j*w2 for j in (-8, -4, -2, -1, 1, 2, 4, 8)})
    pts = [p_ for p_ in pts if lo < p_ < hi]
    opts = dict(points=pts, limit=400, epsabs=0, epsrel=1e-13)
    Z = quad(f, lo, hi, **opts)[0]
    M1 = quad(lambda yy: yy*f(yy), lo, hi, **opts)[0]/Z
    M2 = quad(lambda yy: (yy - M1)**2*f(yy), lo, hi, **opts)[0]/Z
    return Z, M1, M2

worst = 0.0
nfail = 0
cases = []
for k in range(8):                                      # random interior cases
    D_ = rng.uniform(0.1, 2.0); tt = rng.uniform(0.05, 2.0)
    xa, xb = rng.normal(0, 1.5, 2); uu = rng.uniform(0.02, 0.98)*tt
    cases.append((D_, tt, xa, xb, uu))
for frac in (1e-6, 1e-3, 1 - 1e-3, 1 - 1e-6):          # near the boundaries u->0, u->tau
    cases.append((0.5, 0.25, 0.3, -0.7, frac*0.25))
print(" D       tau     x       x'      u/tau      relerr(Z)  relerr(mean)  relerr(var)")
for (D_, tt, xa, xb, uu) in cases:
    Z, M1, M2 = moments_1d(xa, xb, uu, tt, D_)
    Zth = p0(xa, xb, tt, D_)
    mth = ((tt - uu)*xa + uu*xb)/tt
    vth = 2*D_*uu*(tt - uu)/tt
    eZ = abs(Z/Zth - 1)
    em = abs(M1 - mth)/max(abs(mth), np.sqrt(vth))      # scale: the larger of |m| and sigma
    ev = abs(M2/vth - 1)
    errs = [eZ, em, ev]
    if any((not np.isfinite(e)) or e > 1e-8 for e in errs):
        nfail += 1
    worst = max(worst, *errs)
    print(f"{D_:7.4f} {tt:7.4f} {xa:7.3f} {xb:7.3f} {uu/tt:10.3e}   {eZ:9.2e}  {em:11.2e}  {ev:10.2e}")
print(f"A2 worst relative error = {worst:.2e}; cases failing tol 1e-8: {nfail} of {len(cases)}")

# ---------------------------------------------------------------- A3 sampled paths
print("\n=== A3: importance-weighted free Brownian paths (3D) ===")
D_ = 0.5; tt = 1.0
xa = np.array([0.4, -0.3, 0.2]); xb = np.array([-0.5, 0.6, 0.1])
M = 64                       # time steps
P = 400_000                  # paths
dt = tt/M
inc = rng.normal(0.0, np.sqrt(2*D_*dt), size=(P, M, 3)).astype(np.float64)
W = xa + np.cumsum(inc, axis=1)          # W[:, k-1] = position at time k*dt
def rho0_3d(a, b, t):
    return np.exp(-np.sum((a - b)**2, axis=-1)/(4*D_*t))/(4*np.pi*D_*t)**1.5
print(" u/tau   ESS/P   max|mean-m|/se   max|var-s2|/se   max|offdiag|/se")
fails3 = 0
for k in (8, 19, 32, 45, 56):
    uu = k*dt
    Y = W[:, k - 1]
    w = rho0_3d(Y, xb, tt - uu)
    w = w/np.sum(w)
    ess = 1.0/np.sum(w**2)
    mean = w @ Y
    C = (Y - mean).T @ ((Y - mean)*w[:, None])
    mth = ((tt - uu)*xa + uu*xb)/tt
    s2 = 2*D_*uu*(tt - uu)/tt
    # standard errors from the effective sample size
    se_mean = np.sqrt(s2/ess)
    se_var = s2*np.sqrt(2.0/ess)
    se_off = s2/np.sqrt(ess)
    zm = np.max(np.abs(mean - mth))/se_mean
    zv = np.max(np.abs(np.diag(C) - s2))/se_var
    zo = np.max(np.abs(C[np.triu_indices(3, 1)]))/se_off
    if max(zm, zv, zo) > 5 or not np.isfinite(max(zm, zv, zo)):
        fails3 += 1
    print(f" {uu/tt:5.3f}  {ess/P:6.3f}   {zm:12.2f}   {zv:14.2f}   {zo:14.2f}")
print(f"A3: cases with any |z| > 5: {fails3} of 5")
# a wrong covariance (factor 2 off) must be detected by the same statistic:
uu = 32*dt; Y = W[:, 31]; w = rho0_3d(Y, xb, tt - uu); w /= w.sum(); ess = 1/np.sum(w**2)
mean = w @ Y; C = (Y - mean).T @ ((Y - mean)*w[:, None])
s2wrong = D_*uu*(tt - uu)/tt
print("control: z for wrong sigma2 = D u(tau-u)/tau at u=tau/2:",
      f"{np.max(np.abs(np.diag(C) - s2wrong))/(s2wrong*np.sqrt(2/ess)):.1f}")
