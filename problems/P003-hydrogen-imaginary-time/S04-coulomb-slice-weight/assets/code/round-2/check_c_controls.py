"""
check_c_controls.py -- control for part (c): the SAME pipeline
(slice_kernel.build_matrices: phi-quadrature of the Gaussian-averaged
potential, v-substitution, Legendre projection, composite-GL Nystrom, eigh)
run with the harmonic potential V = (k/2)|y|^2, D = 1/2, k = 1, for which the
spectrum of T_tau is known in closed form (eqs. (C12)-(C14) of the answer):

  w(x,x') = Nn exp(-alpha(|x|^2+|x'|^2) + beta x.x'),
  alpha = 1/(4 D tau) + k tau/6,  beta = 1/(2 D tau) - k tau/6,
  Nn = (4 pi D tau)^(-3/2) exp(-k D tau^2/2),
  gamma = sqrt(4 alpha^2 - beta^2),  lambda0 = sqrt(pi/(alpha + gamma/2)),
  theta = beta/(2 alpha + gamma),
  eigenvalues in partial wave l:  Nn lambda0^3 theta^(l + 2 n_r),  n_r = 0, 1, 2, ...

The exact side uses none of the code under test.  Also printed: the exact HO
levels (N + 3/2) and -ln(lambda)/tau, to show the O(tau^2) size of the
approximation itself for a smooth potential (not a pass/fail item).

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 check_c_controls.py
"""
import numpy as np
from scipy.linalg import eigh
from slice_kernel import build_matrices, Harmonic

D = 0.5; k = 1.0
print("=== HO control: numerical top eigenvalues of K_l vs exact Gaussian-kernel spectrum ===")
nfail = 0
for tau in (0.5, 0.125, 0.03125):
    alpha = 1/(4*D*tau) + k*tau/6
    beta = 1/(2*D*tau) - k*tau/6
    Nn = (4*np.pi*D*tau)**-1.5*np.exp(-k*D*tau**2/2)
    gam = np.sqrt(4*alpha**2 - beta**2)
    lam0 = np.sqrt(np.pi/(alpha + gam/2))
    theta = beta/(2*alpha + gam)
    for (m, R) in ((14, 12.0), (10, 12.0), (14, 9.0)):
        P = min(0.5, 1.4*np.sqrt(tau)); P = R/np.ceil(R/P)
        r, w, mats, npairs = build_matrices(R, P, m, Harmonic(k), D, tau, nphi=192, nv=64)
        N = len(r)
        for l in (0, 1, 2):
            ev = eigh(mats[l], eigvals_only=True, subset_by_index=[N - 3, N - 1])[::-1]
            ex = np.array([Nn*lam0**3*theta**(l + 2*nr) for nr in range(3)])
            rel = np.abs(ev/ex - 1)
            bad = (not np.all(np.isfinite(ev))) or np.max(rel) > 1e-10
            nfail += bad
            Enum = -np.log(ev)/tau
            print(f" tau={tau:7.5f} m={m} R={R:4.1f} l={l}: rel err = {rel[0]:.1e} {rel[1]:.1e} {rel[2]:.1e}"
                  f"   -ln(lam)/tau = {Enum[0]:.10f} {Enum[1]:.10f} {Enum[2]:.10f}"
                  f"   exact HO (N+3/2) = {[l + 2*nr + 1.5 for nr in range(3)]}  {'FAIL' if bad else 'ok'}")
print(f"HO control failures (tol 1e-10 relative): {nfail} of 27")

# negative control: deliberately mislabel l (compare l=1 numerics to the l=0 exact
# values); a pipeline that confused partial waves would pass this and fail above.
tau = 0.125
alpha = 1/(4*D*tau) + k*tau/6; beta = 1/(2*D*tau) - k*tau/6
Nn = (4*np.pi*D*tau)**-1.5*np.exp(-k*D*tau**2/2)
gam = np.sqrt(4*alpha**2 - beta**2); lam0 = np.sqrt(np.pi/(alpha + gam/2)); theta = beta/(2*alpha + gam)
r, w, mats, _ = build_matrices(12.0, 0.495, 14, Harmonic(k), D, tau, nphi=192, nv=64)
ev1 = eigh(mats[1], eigvals_only=True, subset_by_index=[len(r) - 1, len(r) - 1])[0]
print(f"negative control: l=1 top eigenvalue vs l=0 exact top: rel diff = {abs(ev1/(Nn*lam0**3) - 1):.3e}")
