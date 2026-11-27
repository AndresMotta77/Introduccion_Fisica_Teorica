"""
check_c_kernel.py -- checks of the partial-wave reduction used in part (c).

C1  Free kernel (V = 0): the v-route radial kernel (C6) vs
      l = 0: the elementary image form (4 pi D tau)^(-1/2)[e^{-(r-r')^2/4Dtau} - e^{-(r+r')^2/4Dtau}],
      l = 0,1,2: the direct definition K_l = 2 pi r r' int_{-1}^{1} dmu P_l(mu) rho0(|x-x'|)
             evaluated by 4000-point Gauss-Legendre in mu (no v substitution).
C2  Coulomb kernel, hydrogen: (C6) vs the direct definition
      K_l = 2 pi r r' int dmu P_l(mu) rho0 exp(-I_V(x,x')),
    with x = r z^, x' = r'(sin g, 0, cos g) built as 3D vectors and I_V from
    the 3D-vector form (B7) at every mu node (no a^2 = ((1-t)r+tr')^2 - b^2 v
    simplification, no v substitution).
C3  Reconstruction: sum_{l<=Lmax} (2l+1)/(4pi) w_l(r,r') P_l(mu) -> w(r,r',mu)
    (normalisation of the expansion (C2)), using w_l = K_l/(r r') from (C6).

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 check_c_kernel.py
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre
from slice_kernel import radial_kernels, Coulomb, I_coulomb_gl


class Zero:
    def avg(self, a, b2):
        return np.zeros_like(a)


D = 0.5
print("=== C1: free kernel ===")
nf = 0
for tau in (0.5, 0.0625):
    pairs = np.array([(0.01, 0.02), (0.1, 0.3), (0.5, 0.7), (1.0, 1.4), (3.0, 3.2), (10.0, 10.5)])
    r1, r2 = pairs[:, 0], pairs[:, 1]
    K = radial_kernels(r1, r2, Zero(), D, tau, nphi=16, nv=48)
    img = (np.exp(-(r1 - r2)**2/(4*D*tau)) - np.exp(-(r1 + r2)**2/(4*D*tau)))/np.sqrt(4*np.pi*D*tau)
    xm, wm = leggauss(4000)
    for i, (a, b) in enumerate(pairs):
        rho0 = np.exp(-(a*a + b*b - 2*a*b*xm)/(4*D*tau))/(4*np.pi*D*tau)**1.5
        direct = [2*np.pi*a*b*np.sum(wm*eval_legendre(l, xm)*rho0) for l in (0, 1, 2)]
        rel_img = abs(K[0][i]/img[i] - 1)
        rel = [abs(K[l][i] - direct[l])/max(abs(direct[l]), 1e-300) for l in (0, 1, 2)]
        bad = rel_img > 1e-10 or max(rel) > 1e-8
        nf += bad
        print(f" tau={tau:6.4f} r={a:5.2f} r'={b:5.2f}  K0/image-1={rel_img:8.1e}  "
              f"rel vs direct (l=0,1,2) = {rel[0]:8.1e} {rel[1]:8.1e} {rel[2]:8.1e}")
print(f"C1 failures: {nf}")

print("\n=== C2: Coulomb kernel (hydrogen) : (C6) vs direct mu-quadrature of the definition ===")
nf = 0
pot = Coulomb(1.0)
for tau in (0.5, 0.125):
    for (a, b) in ((0.02, 0.05), (0.2, 0.35), (0.8, 1.1), (2.5, 2.9)):
        K = radial_kernels(np.array([a]), np.array([b]), pot, D, tau, nphi=64, nv=64)
        nmu = 1500
        xm, wm = leggauss(nmu)
        # Map mu-nodes towards mu=1 where rho0 is concentrated: mu = 1 - 2 s^2 with s in [0,1]
        # (pure change of variables, Jacobian 4 s), keeps the check independent of v.
        s = 0.5*(xm + 1); ws = 0.5*wm
        mu = 1 - 2*s**2; wmu = 4*s*ws
        x = np.array([0.0, 0.0, a])
        vals = np.empty(nmu)
        for k in range(nmu):
            g = np.arccos(np.clip(mu[k], -1, 1))
            xp = b*np.array([np.sin(g), 0.0, np.cos(g)])
            Iv = I_coulomb_gl(x, xp, D, 1.0, tau, nphi=120)
            vals[k] = np.exp(-np.sum((x - xp)**2)/(4*D*tau))/(4*np.pi*D*tau)**1.5*np.exp(-Iv)
        for l in (0, 1, 2):
            direct = 2*np.pi*a*b*np.sum(wmu*eval_legendre(l, mu)*vals)
            rel = abs(K[l][0] - direct)/abs(direct)
            nf += rel > 1e-8
            print(f" tau={tau:5.3f} r={a:4.2f} r'={b:4.2f} l={l}:  (C6)={K[l][0]:+.12e}  direct={direct:+.12e}  rel={rel:.1e}")
print(f"C2 failures (tol 1e-8): {nf}")

print("\n=== C3: reconstruction of w from its partial waves ===")
tau = 0.5
a, b = 0.6, 0.9
Lmax = 30
K = radial_kernels(np.array([a]), np.array([b]), pot, D, tau, ls=tuple(range(Lmax + 1)), nphi=64, nv=64)
for g in (0.0, 0.7, 1.6, 3.0):
    mu = np.cos(g)
    x = np.array([0.0, 0.0, a]); xp = b*np.array([np.sin(g), 0.0, np.cos(g)])
    w = np.exp(-np.sum((x - xp)**2)/(4*D*tau))/(4*np.pi*D*tau)**1.5*np.exp(-I_coulomb_gl(x, xp, D, 1.0, tau, 200))
    rec = sum((2*l + 1)/(4*np.pi)*(K[l][0]/(a*b))*eval_legendre(l, mu) for l in range(Lmax + 1))
    print(f" gamma={g:3.1f}:  w = {w:.12e}   sum_l<= {Lmax} = {rec:.12e}   rel = {abs(rec/w-1):.1e}")
