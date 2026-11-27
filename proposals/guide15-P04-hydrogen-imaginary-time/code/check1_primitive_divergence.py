"""
check1_primitive_divergence.py

Pilot check 1 for the Guide-15 Project 04 proposal (hydrogen by imaginary time).

Units: Hartree atomic units, hbar = m_e = e = 4 pi eps0 = 1, infinite proton mass.
H = -(1/2) Laplacian - 1/r.  Free kernel rho0(r, r'; t) = (2 pi t)^(-3/2) exp(-|r - r'|^2 / (2 t)).

What this script does, each part recomputed from the problem statement and not
from any result in the proposal text:

  (1a) Symbolic: the local radial integral of the primitive bead weight,
       I(delta) = int_delta^1 r^2 exp(a / r) dr, diverges as delta -> 0 for any a > 0.
       sympy is asked for the limit directly, and separately for the elementary
       lower bound (a^3 / 6) ln(1 / delta).
  (1b) Numerical: I(delta) evaluated with mpmath at 50 digits, for a = dtau in
       {0.05, 0.1, 0.2}, together with the lower bound. Mutant: the repulsive
       weight exp(-a / r) must give a convergent integral, so the check is able to
       tell the two cases apart.
  (1c) Continuum contrast: for 3D Brownian motion started at x, E_x[1/|B_s|] equals
       erf(|x| / sqrt(2 s)) / |x|, and at x = 0 equals sqrt(2 / (pi s)). Checked by
       direct Monte Carlo sampling of Gaussian points, which does not use the formula.
  (1d) Smeared (Jensen / Kole-De Raedt) diagonal potential
       V_eff(r; tau) = -(1/tau) int_0^tau du erf(r / sqrt(2 sigma^2(u))) / r,
       sigma^2(u) = u (tau - u) / tau. Checked: V_eff(0; tau) = -sqrt(2 pi / tau)
       by quadrature, and V_eff(r; tau) -> -1/r for r >> sqrt(tau).

Fixed seed. Library versions printed at the top of the output.
"""
import sys
import numpy as np
import scipy
from scipy import integrate, special
import sympy as sp
import mpmath as mp

print("python", sys.version.split()[0], "| numpy", np.__version__, "| scipy", scipy.__version__,
      "| sympy", sp.__version__, "| mpmath", mp.__version__)
rng = np.random.default_rng(20261004)

# ---------------------------------------------------------------- (1a) symbolic
print("\n(1a) symbolic")
r, a, d = sp.symbols("r a delta", positive=True)
# Lower bound used in the proposal: exp(x) >= x^3/3! for x >= 0, so r^2 exp(a/r) >= a^3/(6 r).
x = sp.symbols("x", nonnegative=True)
taylor_gap = sp.exp(x) - x**3 / 6
# exp(x) - x^3/6 = 1 + x + x^2/2 + sum_{n>=4} x^n/n!  >= 0 term by term; check the first terms symbolically
print("  series of exp(x) - x^3/6 about 0:", sp.series(taylor_gap, x, 0, 6))
lower = sp.integrate(a**3 / (6 * r), (r, d, 1))
print("  int_delta^1 a^3/(6 r) dr =", sp.simplify(lower))
print("  limit of that bound as delta -> 0+ :", sp.limit(lower, d, 0, "+"))
# Direct limit of the actual integral for a concrete a
a_val = sp.Rational(1, 10)
I_delta = sp.integrate(r**2 * sp.exp(a_val / r), (r, d, 1))
print("  sympy closed form for a = 1/10:", I_delta)
try:
    lim = sp.limit(I_delta, d, 0, "+")
    print("  sympy limit as delta -> 0+ :", lim)
except Exception as exc:  # report, do not hide
    print("  sympy limit failed:", repr(exc))

# ---------------------------------------------------------------- (1b) numerical
print("\n(1b) numerical, mpmath 50 digits")
mp.mp.dps = 50


def I_num(a, delta, sign=+1):
    f = lambda rr: rr**2 * mp.e**(sign * a / rr)
    # split the interval geometrically so the quadrature resolves the steep end
    pts = [mp.mpf(delta)]
    while pts[-1] < 1:
        pts.append(min(pts[-1] * 2, mp.mpf(1)))
    return mp.quad(f, pts)


for a in (0.05, 0.1, 0.2):
    print(f"  a = dtau = {a}")
    print("    delta        I_attr(delta)            bound a^3/6 ln(1/delta)   I_rep(delta) [mutant]")
    for delta in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4):
        Ia = I_num(mp.mpf(a), mp.mpf(delta), +1)
        Ir = I_num(mp.mpf(a), mp.mpf(delta), -1)
        bnd = mp.mpf(a)**3 / 6 * mp.log(1 / mp.mpf(delta))
        ok = Ia >= bnd
        print(f"    {delta:8.0e}   {mp.nstr(Ia, 12):>24}   {mp.nstr(bnd, 8):>14}  ok={ok}   {mp.nstr(Ir, 10)}")
    # mutant converges: limit value is int_0^1 r^2 exp(-a/r) dr
    Ir0 = I_num(mp.mpf(a), mp.mpf(1e-12), -1)
    print(f"    repulsive mutant at delta=1e-12: {mp.nstr(Ir0, 12)}  (finite, as it must be)")

# ---------------------------------------------------------------- (1c) continuum contrast
print("\n(1c) Brownian expectation E_x[1/|B_s|], Monte Carlo vs erf formula")
n = 4_000_000
for s in (0.01, 0.1, 1.0):
    for xnorm in (0.0, 0.3, 1.0, 3.0):
        y = rng.normal(0.0, np.sqrt(s), size=(n, 3))
        y[:, 0] += xnorm
        inv = 1.0 / np.linalg.norm(y, axis=1)
        mc = inv.mean()
        # standard error is formally finite: E[1/|y|^2] < inf in 3D
        se = inv.std(ddof=1) / np.sqrt(n)
        exact = np.sqrt(2 / (np.pi * s)) if xnorm == 0 else special.erf(xnorm / np.sqrt(2 * s)) / xnorm
        print(f"  s={s:5.2f} |x|={xnorm:4.1f}  MC={mc:.5f} +- {se:.5f}   formula={exact:.5f}   z={(mc-exact)/se:+.2f}")
t = 0.3
print(f"  bound sup_x E_x int_0^t ds/|B_s| <= 2 sqrt(2 t/pi); t={t}: {2*np.sqrt(2*t/np.pi):.5f}"
      f"  (quadrature of sqrt(2/(pi s)): {integrate.quad(lambda s: np.sqrt(2/(np.pi*s)), 0, t)[0]:.5f})")

# ---------------------------------------------------------------- (1d) smeared diagonal potential
print("\n(1d) smeared diagonal potential V_eff(r; tau)")


def V_eff(rr, tau):
    def integrand(u):
        sig2 = u * (tau - u) / tau
        if rr == 0.0:
            return -np.sqrt(2 / np.pi) / np.sqrt(sig2)
        return -special.erf(rr / np.sqrt(2 * sig2)) / rr
    # endpoint singularity u^{-1/2} at r=0 is integrable; use the algebraic weight via 'alg'
    if rr == 0.0:
        val, err = integrate.quad(lambda u: -np.sqrt(2 / np.pi) * np.sqrt(tau),
                                  0, tau, weight="alg", wvar=(-0.5, -0.5))
    else:
        val, err = integrate.quad(integrand, 0, tau, limit=200)
    return val / tau


for tau in (0.05, 0.1, 0.2, 0.5):
    v0 = V_eff(0.0, tau)
    print(f"  tau={tau:4.2f}  V_eff(0)={v0:.6f}   -sqrt(2 pi/tau)={-np.sqrt(2*np.pi/tau):.6f}"
          f"   V_eff(r=5 sqrt(tau))={V_eff(5*np.sqrt(tau), tau):.5f} vs -1/r={-1/(5*np.sqrt(tau)):.5f}"
          f"   V_eff(r=2)={V_eff(2.0, tau):.6f} vs -0.5")
# mutant: drop the factor sqrt(2/pi) -> must disagree with closed form
tau = 0.1
mut = integrate.quad(lambda u: -1.0 * np.sqrt(tau), 0, tau, weight="alg", wvar=(-0.5, -0.5))[0] / tau
print(f"  mutant (sqrt(2/pi) dropped) at tau=0.1: {mut:.6f} vs {-np.sqrt(2*np.pi/tau):.6f} -> rejected={abs(mut + np.sqrt(2*np.pi/tau)) > 1e-3}")
print("\ndone")
