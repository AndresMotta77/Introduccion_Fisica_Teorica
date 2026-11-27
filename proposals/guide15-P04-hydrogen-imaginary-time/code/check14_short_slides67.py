"""
check14_short_slides67.py

Statements on slides 6 and 7 of the five-minute deck (revised 2026-10-05) not covered by checks 6, 10, 12, 13.

  H1  spring bound: if |r_k - r_{k+-1}| <= 2 then |r_k - r_{k+-1}|^2/(2 dtau) <= 2/dtau (random points in the unit ball)
  H2  the part of the action that depends on bead k, S_k = (|r_{k+1}-r_k|^2 + |r_k-r_{k-1}|^2)/(2 dtau) - dtau/r_k,
      tends to -infinity as r_k -> 0 with the neighbours fixed; the textbook estimate hbar^2/(2 mu r^2) - e^2/r -> +infinity
  H3  the Kole-De Raedt replacement reduces to the old bead factor where it should: for a constant V the bridge
      integral is dtau V; for a linear V it is dtau (V(r_k) + V(r_{k+1}))/2 (Monte Carlo over sampled bridges)
  H4  Jensen's inequality E[e^{-X}] >= e^{-E[X]} for X = int_0^dtau V(X_u) du with V = -1/r over sampled bridges
"""
import numpy as np
import sympy as sp

ok = []
def report(name, passed, detail=""):
    print(f"{name}: {'pass' if passed else 'FAIL'} {detail}")
    ok.append(bool(passed))

rng = np.random.default_rng(14)
def ball(n):
    v = rng.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    return v*rng.uniform(0, 1, size=(n, 1))**(1/3)
dtau = 0.1
a, b = ball(100000), ball(100000)
spring = np.sum((a - b)**2, axis=1)/(2*dtau)
report("H1 spring bound", np.all(np.linalg.norm(a - b, axis=1) <= 2) and spring.max() <= 2/dtau, f"(max {spring.max():.3f} <= {2/dtau:.1f})")

r, dt, A, B = sp.symbols("r dtau A B", positive=True)
Sk = (A + B)/(2*dt) - dt/r
hb, mu, e = sp.symbols("hbar mu e", positive=True)
report("H2 chain: S_k -> -oo", sp.limit(Sk, r, 0, "+") == -sp.oo)
report("H2 textbook: E(r) -> +oo", sp.limit(hb**2/(2*mu*r**2) - e**2/r, r, 0, "+") == sp.oo)

def bridges(x0, x1, n, M):
    u = np.linspace(0, dtau, n + 1)
    dW = rng.normal(0, np.sqrt(dtau/n), size=(M, n, 3))
    W = np.concatenate([np.zeros((M, 1, 3)), np.cumsum(dW, axis=1)], axis=1)
    mean = x0[None, None, :] + (u/dtau)[None, :, None]*(x1 - x0)[None, None, :]
    return u, mean + W - (u/dtau)[None, :, None]*W[:, -1:, :]
x0, x1 = np.array([0.3, 0.1, 0.0]), np.array([0.5, -0.2, 0.1])
u, X = bridges(x0, x1, 200, 4000)
def path_integral(Vvals):
    return np.trapezoid(Vvals, u, axis=1)
const = path_integral(np.full(X.shape[:2], 0.7)).mean()
g = np.array([0.4, -1.1, 0.25])
lin = path_integral(X @ g).mean()
trap = dtau*(x0 @ g + x1 @ g)/2
report("H3 constant V", abs(const - dtau*0.7) < 1e-12, f"({const:.6f} vs {dtau*0.7:.6f})")
report("H3 linear V gives the trapezoid", abs(lin - trap) < 5e-4, f"({lin:.6f} vs {trap:.6f})")

S = path_integral(-1/np.linalg.norm(X, axis=2))
lhs, rhs = np.mean(np.exp(-S)), np.exp(-np.mean(S))
report("H4 Jensen", lhs >= rhs, f"(E[e^-X] = {lhs:.6f} >= e^-E[X] = {rhs:.6f})")

print(f"\nALL PASS {sum(ok)} / {len(ok)}" if all(ok) else f"\nFAILURES: {len(ok) - sum(ok)} of {len(ok)}")
