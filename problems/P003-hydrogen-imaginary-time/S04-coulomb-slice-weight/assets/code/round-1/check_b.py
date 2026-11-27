"""
check_b.py -- checks for part (b) of P003.S04.

B1  Lemma (B3): E[1/|Y|], Y ~ N(m, s^2 1_3)  =  erf(|m|/(sqrt2 s))/|m|.
    Compared with (i) a tensor Gauss-Legendre quadrature in spherical
    coordinates centred on the NUCLEUS (r dr dOmega removes 1/r), m in a
    generic direction, and (ii) Monte Carlo with a fixed seed.
B2  The one-dimensional integral (B7) against a direct quadrature of the
    ORIGINAL definition of I_V: raw free kernels, 1/|y| written as
    (2/sqrt(pi)) int_0^inf dk exp(-k^2 |y|^2), which makes the y-integral a
    product of three 1D integrals of raw kernels; then k and u by adaptive
    quadrature.  Neither the completed square of (a) nor the erf formula
    is used on this side.  Points at, near and far from the nucleus.
B3  Diagonal closed form (B13) against (B7).
B4  Value at the origin (B10) and the uniform bound (B11) on random points.
B5  Small-distance expansion (B14) with its rigorous remainder bound (B15).
B6  Large distance: classical form + erfc bound (B16)-(B17); through-origin
    asymptotics (B19).

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Seed: 20261113.  Run (from this directory):  python3 check_b.py
Revision (run 2): I_coulomb_quad given break points near the phi end points
(code under test changed: only its adaptive-quadrature break points); B6(i)
given a roundoff allowance.  Run 1 log kept as check_b_run1_PARTFAIL.out.
"""
import time
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
from slice_kernel import (h, I_coulomb_quad, I_coulomb_gl, I_diag_closed,
                          I_classical, SQPI)

rng = np.random.default_rng(20261113)
EG = 0.5772156649015329   # Euler's gamma

# ======================================================================= B1
print("=== B1: Gaussian average of 1/|y| (Lemma B3) ===")
def avg_inv_r_sph(mvec, s, nr=400, nc=400, nphi=256):
    """Spherical-coordinate quadrature about the origin of N(y;m,s^2)/|y|."""
    mm = np.linalg.norm(mvec)
    Rmax = mm + 12*s
    xr, wr = np.polynomial.legendre.leggauss(nr)
    r = 0.5*Rmax*(xr + 1); wr = 0.5*Rmax*wr
    xc, wc = np.polynomial.legendre.leggauss(nc)          # cos(theta)
    ph = 2*np.pi*np.arange(nphi)/nphi; wph = 2*np.pi/nphi  # periodic trapezoid
    st = np.sqrt(1 - xc**2)
    nx = st[:, None]*np.cos(ph)[None, :]; ny = st[:, None]*np.sin(ph)[None, :]
    nz = np.broadcast_to(xc[:, None], nx.shape)
    tot = 0.0
    for ri, wri in zip(r, wr):
        d2 = (ri*nx - mvec[0])**2 + (ri*ny - mvec[1])**2 + (ri*nz - mvec[2])**2
        f = np.exp(-d2/(2*s*s))                            # r^2 / r = r
        tot += wri*ri*np.sum(wc[:, None]*f)*wph
    return tot/(2*np.pi*s*s)**1.5

def lemma(mvec, s):
    mm = np.linalg.norm(mvec)
    return np.sqrt(2/np.pi)/s if mm == 0 else erf(mm/(np.sqrt(2)*s))/mm

print(" |m|/s     s       quad/lemma-1    MC/lemma-1   MC_se/lemma")
nf = 0
for ratio in (0.0, 0.01, 0.3, 1.0, 2.5, 5.0):
    s = rng.uniform(0.2, 2.0)
    d = rng.normal(size=3); d /= np.linalg.norm(d)
    mvec = ratio*s*d
    L = lemma(mvec, s)
    Q = avg_inv_r_sph(mvec, s)
    Y = mvec + s*rng.normal(size=(2_000_000, 3))
    vals = 1/np.linalg.norm(Y, axis=1)
    MC = vals.mean(); se = vals.std()/np.sqrt(len(vals))
    ok = abs(Q/L - 1) < 1e-9 and abs(MC - L) < 5*se
    nf += (not ok)
    print(f" {ratio:5.2f}  {s:6.3f}   {Q/L-1:12.2e}   {MC/L-1:11.2e}   {se/L:10.2e}")
print(f"B1 failures (quad tol 1e-9, MC tol 5 se): {nf} of 6")

# ======================================================================= B2
print("\n=== B2: one-dimensional integral (B7) vs direct quadrature of the definition ===")
def p0(a, b, t, D):
    return np.exp(-(a - b)**2/(4*D*t))/np.sqrt(4*np.pi*D*t)

def g1(xa, xb, k, uu, tt, D):
    """int dy p0(xa,y;u) exp(-k^2 y^2) p0(y,xb;tau-u) / p0(xa,xb;tau), raw kernels."""
    lo = min(xa, xb, 0.0) - 40*np.sqrt(D*tt); hi = max(xa, xb, 0.0) + 40*np.sqrt(D*tt)
    w1 = np.sqrt(2*D*uu); w2 = np.sqrt(2*D*(tt - uu))
    pts = {xa, xb, 0.0} | {xa + j*w1 for j in (-6, -3, -1, 1, 3, 6)} \
                        | {xb + j*w2 for j in (-6, -3, -1, 1, 3, 6)}
    if k > 0:
        pts |= {j/k for j in (-3, -1, 1, 3)}
    pts = sorted(p_ for p_ in pts if lo < p_ < hi)
    f = lambda y: p0(xa, y, uu, D)*np.exp(-k*k*y*y)*p0(y, xb, tt - uu, D)
    return quad(f, lo, hi, points=pts, limit=400, epsabs=0, epsrel=1e-12)[0]/p0(xa, xb, tt, D)

def I_direct(x, xp, D, q2, tt):
    def G(uu):
        integrand = lambda k: g1(x[0], xp[0], k, uu, tt, D)*g1(x[1], xp[1], k, uu, tt, D) \
                              * g1(x[2], xp[2], k, uu, tt, D)
        val = quad(integrand, 0, np.inf, limit=400, epsabs=0, epsrel=1e-10)[0]
        return -q2*(2/SQPI)*val
    # change of variable u = tau (1 - cos phi)/2 (independent of the answer)
    F = lambda ph: G(tt*(1 - np.cos(ph))/2)*(tt/2)*np.sin(ph)
    return quad(F, 0, np.pi, limit=200, epsabs=0, epsrel=1e-9)[0]

pts_b2 = [
    ("H  origin",          0.5, 1.0, 0.25, [0, 0, 0],               [0, 0, 0]),
    ("H  x=0, x' near",    0.5, 1.0, 0.25, [0, 0, 0],               [0.05, 0.02, -0.03]),
    ("H  both near",       0.5, 1.0, 0.25, [0.01, 0, 0],            [0, 0.012, 0.005]),
    ("H  through origin",  0.5, 1.0, 0.25, [0.3, 0.1, -0.2],        [-0.3, -0.1, 0.2]),
    ("gen generic",        0.37, 1.9, 0.8, [0.7, -0.2, 0.4],        [0.1, 0.9, -0.3]),
    ("gen far",            0.37, 1.9, 0.8, [4.0, 1.0, -0.5],        [3.6, 1.5, 0.2]),
    ("H  tau=.5 mid",      0.5, 1.0, 0.5,  [2.0, 0, 0],             [1.5, 1.2, 0]),
    ("gen very near",      1.3, 0.6, 0.1,  [0.002, -0.001, 0.0005], [0.003, 0.0, -0.002]),
]
print(" case                 I_direct              I_(B7)quad            I_(B7)GL200           rel(quad)  rel(GL)   t[s]")
nf = 0
for name, D, q2, tt, x, xp in pts_b2:
    x = np.array(x, float); xp = np.array(xp, float)
    t0 = time.time()
    Id = I_direct(x, xp, D, q2, tt)
    dt_ = time.time() - t0
    Iq = I_coulomb_quad(x, xp, D, q2, tt)
    Ig = I_coulomb_gl(x, xp, D, q2, tt, nphi=200)
    e1 = abs(Iq/Id - 1); e2 = abs(Ig/Id - 1)
    ok = np.isfinite(Id) and e1 < 1e-7 and e2 < 1e-7
    nf += (not ok)
    print(f" {name:18s} {Id:20.13e} {Iq:20.13e} {Ig:20.13e}   {e1:8.1e}  {e2:8.1e}  {dt_:5.1f}")
print(f"B2 failures (tol 1e-7 relative): {nf} of {len(pts_b2)}")
# negative control: a variance off by a factor 2 inside (B7) must be detected
name, D, q2, tt, x, xp = pts_b2[4]
x = np.array(x); xp = np.array(xp)
Iwrong = I_coulomb_quad(x, xp, 2*D, q2, tt)   # (B7) with sigma^2 doubled == D -> 2D in (B7); mean unchanged
print(f"negative control (sigma^2 doubled in B7) at '{name}': rel diff vs direct = "
      f"{abs(Iwrong/I_direct(x, xp, D, q2, tt) - 1):.2e}")

# ======================================================================= B3
print("\n=== B3: diagonal closed form (B13) vs (B7) ===")
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
worst = 0
for rr in (1e-4, 1e-2, 0.1, 0.5, 1.0, 2.0, 5.0, 20.0):
    xv = rr*L*np.array([0.6, 0.0, 0.8])
    a = I_diag_closed(rr*L, D, q2, tt); b = I_coulomb_quad(xv, xv, D, q2, tt)
    worst = max(worst, abs(a/b - 1))
    print(f" |x|/sqrt(D tau) = {rr:8.1e}:  closed {a:+.15e}   (B7) {b:+.15e}   rel {abs(a/b-1):.1e}")
print(f"B3 worst relative difference: {worst:.1e} (tol 1e-11)")

# ======================================================================= B4
print("\n=== B4: value at origin and uniform bound ===")
for (D, q2, tt) in ((0.5, 1.0, 0.5), (0.37, 1.9, 0.8), (1.3, 0.6, 0.1)):
    I0 = I_coulomb_quad([0, 0, 0], [0, 0, 0], D, q2, tt)
    print(f" D={D}, q2={q2}, tau={tt}:  I(0,0) = {I0:+.15e}   -q2 sqrt(pi tau/D) = "
          f"{-q2*np.sqrt(np.pi*tt/D):+.15e}")
D, q2, tt = 0.37, 1.9, 0.8
Ib = q2*np.sqrt(np.pi*tt/D)
viol = 0; mx = 0
for _ in range(400):
    sc = 10**rng.uniform(-3, 1.5)*np.sqrt(D*tt)
    x = rng.normal(size=3)*sc; xp = rng.normal(size=3)*sc*10**rng.uniform(-1, 1)
    Iv = I_coulomb_gl(x, xp, D, q2, tt, nphi=200)
    mx = max(mx, -Iv/Ib)
    viol += (Iv > 0) or (-Iv > Ib*(1 + 1e-12))
print(f" 400 random points: max |I|/bound = {mx:.6f}; violations of -bound <= I <= 0: {viol}")

# ======================================================================= B5
print("\n=== B5: small-distance expansion (B14) with remainder bound (B15) ===")
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
I0 = -q2*np.sqrt(np.pi*tt/D)
dirs = [rng.normal(size=3) for _ in range(6)]
print(" eps      |rem|/(q2 sqrt(tau/D) eps^2)   bound/(q2 sqrt(tau/D) eps^2)   ok")
nf = 0
for eps in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
    worst_ratio = 0; worst_bound = 0; okall = True
    for j in range(0, 6, 2):
        ux = dirs[j]/np.linalg.norm(dirs[j]); uxp = dirs[j + 1]/np.linalg.norm(dirs[j + 1])
        x = eps*L*ux; xp = eps*L*uxp*0.7
        Iv = I_coulomb_quad(x, xp, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
        rem = Iv - (I0 + q2/(2*D)*(np.linalg.norm(x) + np.linalg.norm(xp)))
        rx = np.linalg.norm(x)/L; rxp = np.linalg.norm(xp)/L; rd = np.linalg.norm(xp - x)/L
        bound = q2*np.sqrt(tt/D)*((rx**3 + rxp**3)/12
                                  + rd*(rx + rxp + (2 - np.pi/2)*rd)/(3*SQPI))
        okall &= abs(rem) <= bound*(1 + 1e-6) + 1e-14
        scale = q2*np.sqrt(tt/D)*eps**2
        worst_ratio = max(worst_ratio, abs(rem)/scale); worst_bound = max(worst_bound, bound/scale)
    nf += (not okall)
    print(f" {eps:7.1e}   {worst_ratio:14.6f}                 {worst_bound:14.6f}              {okall}")
print(f"B5 cases violating the bound: {nf} of 5")
# coefficient of the linear term measured directly (diagonal and off-diagonal):
for (lab, fx, fxp) in (("diagonal x'=x", 1.0, 1.0), ("x'=0", 1.0, 0.0), ("x'=-x", 1.0, -1.0)):
    e = 1e-5
    ux = np.array([0.36, 0.48, 0.8])
    x = e*L*ux*fx; xp = e*L*ux*fxp
    Iv = I_coulomb_quad(x, xp, D, q2, tt, epsabs=1e-17, epsrel=1e-14)
    slope = (Iv - I0)/(np.linalg.norm(x) + np.linalg.norm(xp))
    print(f" measured (I - I0)/(|x|+|x'|) at eps=1e-5, {lab:14s}: {slope:.8f};  q2/(2D) = {q2/(2*D):.8f}")

# ======================================================================= B6
print("\n=== B6: large distances ===")
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
print(" (i) segment far from the nucleus: (B7) vs classical (B16), erfc bound (B17)")
nf = 0
for R in (2, 4, 8, 16, 64):
    x = R*L*np.array([1.0, 0.2, -0.1]); xp = x + L*np.array([0.5, -0.8, 0.3])
    # distance from origin to the segment
    dvec = xp - x; tst = np.clip(-x @ dvec/(dvec @ dvec), 0, 1); dmin = np.linalg.norm(x + tst*dvec)
    Iv = I_coulomb_quad(x, xp, D, q2, tt, epsabs=1e-18, epsrel=1e-14)
    Ic = I_classical(x, xp, D, q2, tt)
    bnd = q2*tt*L*np.exp(-dmin**2/(D*tt))/(SQPI*dmin**2)
    # roundoff allowance 1e-14 |I| on both sides (run 1 had none and flagged -1.7e-16 as a violation)
    ok = (-1e-14*abs(Iv) <= Iv - Ic <= bnd*(1 + 1e-9) + 1e-14*abs(Iv))
    nf += (not ok)
    print(f"  d/sqrt(Dtau)={dmin/L:6.2f}: I={Iv:+.12e} I_cl={Ic:+.12e} I-I_cl={Iv-Ic:+.2e} bound={bnd:.2e} {ok}")
print(f"  violations: {nf} of 5")
print(" (ii) segment through the nucleus, x' = -x: (B7) vs -(q2 tau/|x|)[ln(|x|/sqrt(D tau)) + gamma/2 + ln 2]")
for kap in (3, 10, 30, 100, 1000):
    x = kap*L*np.array([0.0, 0.6, 0.8])
    Iv = I_coulomb_quad(x, -x, D, q2, tt, epsabs=1e-18, epsrel=1e-13)
    Ias = -(q2*tt/(kap*L))*(np.log(kap) + EG/2 + np.log(2))
    br = -Iv*(kap*L)/(q2*tt)          # = |x| J, should approach ln(kappa) + gamma/2 + ln 2
    print(f"  |x|/sqrt(Dtau)={kap:6d}:  I={Iv:+.10e}  asympt={Ias:+.10e}  "
          f"|x|J - (ln kappa + gamma/2 + ln2) = {br - (np.log(kap) + EG/2 + np.log(2)):+.3e}")
