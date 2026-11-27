"""
check11_slides_v3.py

The few equations of the Slides deck (third version, 2026-10-05) that are not already covered by
checks 9 and 10. Atomic units.

  E1  the intermediate step of the v equation: with u = f v, f = rho^{l+1} e^{-rho}, the radial equation
      u'' = [1 - rho0/rho + l(l+1)/rho^2] u is equivalent to
      v'' + 2((l+1)/rho - 1) v' - (2(l+1)/rho) v = -(rho0/rho) v
  E2  the local energy near the nucleus for l = 0: with u = r + c2 r^2 + c3 r^3,
      -(1/2) u''/u - 1/r = -c2/r - 1/r + O(1), finite exactly when c2 = -1
  E3  the bound-state part of the partition function: sum_{n=1}^{K} n^2 exp(beta/(2 n^2)) >= sum_{n=1}^{K} n^2
      and grows without bound with K (beta = 1, 10, 40)
  E4  the open-path identity <Psi|e^{-beta H}|Psi> = |c0|^2 e^{-beta E0} [1 + sum |c_n/c_0|^2 e^{-beta(E_n - E0)}]
"""
import sympy as sp
import numpy as np

ok = []
def report(name, passed, detail=""):
    print(f"{name}: {'pass' if passed else 'FAIL'} {detail}")
    ok.append(bool(passed))

rho, rho0 = sp.symbols("rho rho0", positive=True)
l = sp.symbols("l", nonnegative=True)
v = sp.Function("v")
f = rho**(l + 1)*sp.exp(-rho)
u = f*v(rho)
radial = sp.diff(u, rho, 2) - (1 - rho0/rho + l*(l + 1)/rho**2)*u
mid = sp.diff(v(rho), rho, 2) + 2*((l + 1)/rho - 1)*sp.diff(v(rho), rho) - 2*(l + 1)/rho*v(rho) + rho0/rho*v(rho)
report("E1 intermediate v equation", sp.simplify(radial/f - mid) == 0)

r, c2, c3 = sp.symbols("r c2 c3")
uu = r + c2*r**2 + c3*r**3
EL = -sp.Rational(1, 2)*sp.diff(uu, r, 2)/uu - 1/r
lead = sp.limit(EL*r, r, 0)
report("E2 coefficient of 1/r in the local energy", sp.simplify(lead - (-c2 - 1)) == 0, f"(r * E_L -> {lead})")
lim = sp.simplify(sp.limit(EL.subs(c2, -1), r, 0))
report("E2 finite when c2 = -1", lim.free_symbols <= {c3} and not lim.has(sp.oo, -sp.oo, sp.zoo), f"(limit {lim})")

good = True
for beta in [1.0, 10.0, 40.0]:
    partial = [sum(n**2*np.exp(beta/(2*n**2)) for n in range(1, K + 1)) for K in (10, 100, 1000)]
    lower = [sum(n**2 for n in range(1, K + 1)) for K in (10, 100, 1000)]
    good &= all(a >= b for a, b in zip(partial, lower)) and partial[2] > partial[1] > partial[0]
    print(f"   beta = {beta}: partial sums to K = 10, 100, 1000: {partial[0]:.4g}, {partial[1]:.4g}, {partial[2]:.4g}")
report("E3 bound-state sum exceeds sum n^2 and grows", good)

b = sp.symbols("beta", positive=True)
E = sp.symbols("E0:4", real=True)
c = sp.symbols("c0:4", positive=True)
lhs = sum(c[n]**2*sp.exp(-b*E[n]) for n in range(4))
rhs = c[0]**2*sp.exp(-b*E[0])*(1 + sum((c[n]/c[0])**2*sp.exp(-b*(E[n] - E[0])) for n in range(1, 4)))
report("E4 open-path factorisation", sp.simplify(lhs - rhs) == 0)

print(f"\nALL PASS {sum(ok)} / {len(ok)}" if all(ok) else f"\nFAILURES: {len(ok) - sum(ok)} of {len(ok)}")
