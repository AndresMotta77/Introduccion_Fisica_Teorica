"""
check13_short_beads.py

The discretisation written on slide 5 of the five-minute deck (revised 2026-10-05):

  G1  one slice of the kinetic term: dtau * (1/2) |(r_{k+1}-r_k)/dtau|^2 = |r_{k+1}-r_k|^2 / (2 dtau)
  G2  for a smooth path the two sums converge to the integrals they replace:
      sum_k |r_{k+1}-r_k|^2/(2 dtau) -> int (1/2)|rdot|^2 dtau and sum_k dtau V(r_k) -> int V dtau
      (test path r(tau) = (1 + 0.5 sin(2 pi tau/T), 0.3 tau, 0), V = -1/r, T = 1; errors fall as N grows)
  G3  e^{-S_E} with the discretised action equals the product over slices of the spring and bead factors
Note: the sums replace the integrals for smooth paths. The paths that dominate the path integral are
not smooth; for them the spring sum does not converge to a finite integral, but the product of Gaussian
factors is still the correct short-time kernel. The slide's approximation sign refers to the smooth case.
"""
import numpy as np
import sympy as sp
from scipy import integrate

ok = []
def report(name, passed, detail=""):
    print(f"{name}: {'pass' if passed else 'FAIL'} {detail}")
    ok.append(bool(passed))

dt = sp.symbols("dtau", positive=True)
x = sp.symbols("x0:3", real=True)
report("G1 slice of the kinetic term", sp.simplify(dt*sp.Rational(1, 2)*sum((xi/dt)**2 for xi in x) - sum(xi**2 for xi in x)/(2*dt)) == 0)

T = 1.0
def r(t):
    return np.array([1 + 0.5*np.sin(2*np.pi*t/T), 0.3*t, 0.0*t])
def rdot(t):
    return np.array([0.5*2*np.pi/T*np.cos(2*np.pi*t/T), 0.3 + 0*t, 0.0*t])
K_exact = integrate.quad(lambda t: 0.5*np.sum(rdot(t)**2), 0, T)[0]
V_exact = integrate.quad(lambda t: -1/np.linalg.norm(r(t)), 0, T)[0]
errs = []
for N in [10, 100, 1000]:
    tk = np.linspace(0, T, N + 1); d = T/N
    R = r(tk)
    K = np.sum(np.sum(np.diff(R, axis=1)**2, axis=0))/(2*d)
    Vs = d*np.sum(-1/np.linalg.norm(R[:, :-1], axis=0))
    errs.append((abs(K - K_exact), abs(Vs - V_exact)))
    print(f"   N = {N:5d}: kinetic sum {K:.6f} (exact {K_exact:.6f}), potential sum {Vs:.6f} (exact {V_exact:.6f})")
report("G2 sums converge for a smooth path", errs[2][0] < errs[1][0] < errs[0][0] and errs[2][1] < errs[1][1] < errs[0][1] and errs[2][0] < 1e-4 and errs[2][1] < 1e-3)

a = sp.symbols("a0:4", real=True); b = sp.symbols("b0:4", real=True)
lhs = sp.exp(-(sum(a) + sum(b)))
rhs = sp.prod([sp.exp(-a[k])*sp.exp(-b[k]) for k in range(4)])
report("G3 weight factorises into spring and bead factors", sp.simplify(lhs - rhs) == 0)

print(f"\nALL PASS {sum(ok)} / {len(ok)}" if all(ok) else f"\nFAILURES: {len(ok) - sum(ok)} of {len(ok)}")
