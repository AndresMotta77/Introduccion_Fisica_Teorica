"""
check_slice_weight.py -- quadrature error of slice_weight.slice_action.

Reference: adaptive quadrature of the same phi integral, copied from
S04-coulomb-slice-weight/assets/code/round-3/slice_kernel.py (I_coulomb_quad,
audited in S04), and, for the oscillator, the closed form
    I = dtau (x^2 + x.y + y^2)/6 + dtau^2/4        (3D; S03's 1D weight times three).
A second, independent reference for the Coulomb case integrates <V> = -erf(a/b)/a
over u directly (no phi substitution) with scipy.quad, on a few pairs.

Pairs tested, for dtau in {1/2, 1/8, 1/32}:
  (i)  'typical': x drawn from |psi_1s|^2-like radii, y = x + sqrt(dtau) N(0,1);
  (ii) 'nucleus': |x| in {1e-4, 1e-3, 1e-2, 0.1} * sqrt(dtau), y typical;
  (iii)'both near': both beads within 0.1 sqrt(dtau) of the nucleus.
Run 1 used one 32-point panel on [0, pi] and failed (ii) (4.6e-4; kept as
check_slice_weight.run1.out). Run 2 tests the graded rule of slice_weight.py.
Declared failure (before running): the chosen rule (16 nodes per panel) has max |dI| > 1e-6
on (i), or > 1e-4 on (ii)-(iii); or the harmonic case differs from the closed form
by more than 1e-12.
What this would not catch: an error shared by the bridge formula itself (both
references use <V> = -erf(a/b)/a, derived and checked in S04).
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
from slice_weight import slice_action, gl_rule, POT_COULOMB, POT_HARMONIC

D = 0.5
SQPI = np.sqrt(np.pi)


def h_np(z):
    return 2/SQPI if z < 1e-8 else erf(z)/z


def I_quad_phi(x, xp, tau):
    """S04 I_coulomb_quad with q2 = 1, D = 1/2 (same break points)."""
    def zphi(phi):
        y0 = np.cos(phi/2)**2*x + np.sin(phi/2)**2*xp
        return np.linalg.norm(y0)/(np.sqrt(D*tau)*np.sin(phi))
    f = lambda phi: h_np(zphi(phi))
    L = np.sqrt(D*tau)
    fx = np.linalg.norm(x)/L; fxp = np.linalg.norm(xp)/L
    pts = set()
    for c in (0.1, 1.0, 10.0):
        if 0 < c*fx < 1.0:
            pts.add(c*fx)
        if 0 < c*fxp < 1.0:
            pts.add(np.pi - c*fxp)
    pts = sorted(pts)
    val = quad(f, 0.0, np.pi, epsabs=1e-15, epsrel=1e-13, limit=500,
               points=pts if pts else None)[0]
    return -0.5*np.sqrt(tau/D)*val


def I_quad_u(x, xp, tau):
    """Direct u-integral of <V>_u = -erf(a/b)/a, b^2 = 4 D u (tau-u)/tau."""
    def f(u):
        t = u/tau
        a = np.linalg.norm((1-t)*x + t*xp)
        b = np.sqrt(4*D*u*(tau-u)/tau)
        if b == 0:
            return -1.0/a
        return -h_np(a/b)/b
    return quad(f, 0.0, tau, epsabs=1e-14, epsrel=1e-12, limit=500)[0]


def nb(x, y, tau, n, pot):
    gx, gw = gl_rule(n)
    return slice_action(x[0], x[1], x[2], y[0], y[1], y[2], tau, gx, gw, pot)


rng = np.random.default_rng(20261126)
NS = (8, 12, 16, 24)   # nodes per panel; each half [0,pi/2], [pi/2,pi] has >= 1 panel
print("Coulomb: |I_GL(n) - I_ref|, reference = adaptive phi quadrature (S04)")
fail = False
for tau in (0.5, 0.125, 0.03125):
    sets = {}
    # (i) typical
    r = rng.gamma(3.0, 0.5, size=60)            # radial law of |psi_1s|^2
    u = rng.normal(size=(60, 3)); u /= np.linalg.norm(u, axis=1)[:, None]
    X = r[:, None]*u
    Y = X + np.sqrt(tau)*rng.normal(size=(60, 3))
    sets["typical"] = list(zip(X, Y))
    # (ii) one bead near the nucleus
    pairs = []
    for c in (1e-4, 1e-3, 1e-2, 0.1):
        for _ in range(5):
            d = rng.normal(size=3); d /= np.linalg.norm(d)
            x = c*np.sqrt(tau)*d
            y = x + np.sqrt(tau)*rng.normal(size=3)
            pairs.append((x, y))
    sets["nucleus"] = pairs
    # (iii) both near
    pairs = []
    for _ in range(10):
        x = 0.1*np.sqrt(tau)*rng.normal(size=3)/np.sqrt(3)
        y = 0.1*np.sqrt(tau)*rng.normal(size=3)/np.sqrt(3)
        pairs.append((x, y))
    sets["both near"] = pairs
    for name, pairs in sets.items():
        ref = np.array([I_quad_phi(x, y, tau) for x, y in pairs])
        line = f"tau={tau:<8} {name:<10}"
        for n in NS:
            got = np.array([nb(x, y, tau, n, POT_COULOMB) for x, y in pairs])
            err = np.max(np.abs(got - ref))
            line += f"  n={n}: {err:.1e}"
            if n == 16:
                lim = 1e-6 if name == "typical" else 1e-4
                if err > lim:
                    fail = True
        print(line)

print()
print("Second reference (direct u-integral) vs adaptive phi quadrature, 6 pairs per tau")
for tau in (0.5, 0.03125):
    errs = []
    for _ in range(6):
        x = rng.normal(size=3); y = x + np.sqrt(tau)*rng.normal(size=3)
        errs.append(abs(I_quad_u(x, y, tau) - I_quad_phi(x, y, tau)))
    print(f"tau={tau}: max |I_u - I_phi| = {max(errs):.1e}")

print()
print("Harmonic: |I_GL(16) - closed form|")
for tau in (0.5, 0.125, 0.03125):
    errs = []
    for _ in range(50):
        x = rng.normal(size=3); y = x + np.sqrt(tau)*rng.normal(size=3)
        cf = tau*(x@x + x@y + y@y)/6 + tau**2/4
        errs.append(abs(nb(x, y, tau, 16, POT_HARMONIC) - cf))
    e = max(errs)
    print(f"tau={tau}: max err = {e:.1e}")
    if e > 1e-12:
        fail = True
print()
print("RESULT:", "FAIL" if fail else "PASS")
