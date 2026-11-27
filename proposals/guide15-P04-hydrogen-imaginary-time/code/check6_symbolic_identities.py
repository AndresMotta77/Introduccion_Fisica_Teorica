"""
check6_symbolic_identities.py

Symbolic checks of the identities written out by hand in the proposal, each recomputed
from its definition with sympy. Every line prints the residual, which must simplify to 0
(or the stated value).

  S1  Laplacian of exp(-u(r)) in 3D:  lap Psi / Psi = u'^2 - u'' - 2 u'/r
  S2  local energy for the cusp guide u = alpha r + (1-alpha) r/(1+r), closed form
  S3  local energy of the Gaussian guide u = a r^2: 3a - 2 a^2 r^2 - 1/r
  S4  importance-sampled DMC equation: with f = Psi Phi and d_tau Phi = (1/2) lap Phi - (V - E_T) Phi,
      d_tau f = (1/2) lap f - div(f F) - (E_L - E_T) f,   F = grad ln Psi   (3D Cartesian, generic Psi, Phi)
  S5  free kernel: int dp/(2 pi) exp(i p x - t p^2/2) = (2 pi t)^(-1/2) exp(-x^2/(2t))
  S6  Gaussian average of 1/|y| in 3D: angular integral and final erf form
  S7  int_0^tau du / sqrt(u (tau - u)) = pi, and V_eff(0; tau) = -sqrt(2 pi / tau)
  S8  first-order shift of the truncated potential: int_0^delta 4 r^2 (1/r - 1/delta) dr = (2/3) delta^2
  S9  Kustaanheimo-Stiefel / Duru-Kleinert energy algebra: sqrt(-8E)(N + 2) = 4 with N = 2(n-1) gives E = -1/(2 n^2)
  S10 Hardy-based lower bound: min_x (x^2/2 - 2x) = -2
  S11 1s expectation values with the radial measure: <r> = 3/2, <1/r> = 1, and the wrong-measure value 1/2
  S12 mixed/VMC extrapolation: with Psi = Phi0 + eps*chi, 2<A>_mix - <A>_VMC = <A>_0 + O(eps^2)
"""
import sympy as sp

r, a, al, t, x, p, d, tau, u = sp.symbols("r a alpha t x p delta tau u", positive=True)
U = sp.Function("U")
ok = []


def report(name, expr, target=0):
    res = sp.simplify((expr - target).rewrite(sp.erf))   # erfc -> 1 - erf before simplifying
    print(f"{name}: residual = {res}")
    ok.append(res == 0)


# S1
Psi = sp.exp(-U(r))
lap = sp.diff(r**2 * sp.diff(Psi, r), r) / r**2
report("S1", sp.simplify(lap / Psi) - (sp.diff(U(r), r)**2 - sp.diff(U(r), r, 2) - 2 * sp.diff(U(r), r) / r))

# S2
uc = al * r + (1 - al) * r / (1 + r)
Pc = sp.exp(-uc)
ELc = -sp.Rational(1, 2) * sp.diff(r**2 * sp.diff(Pc, r), r) / r**2 / Pc - 1 / r
up = al + (1 - al) / (1 + r)**2
closed = -sp.Rational(1, 2) * up**2 - (1 - al) / (1 + r)**3 - (1 - al) * (2 + r) / (1 + r)**2
report("S2", ELc - closed)
print("    E_L(0) for the cusp guide:", sp.simplify(sp.limit(closed, r, 0)), "| E_L(inf):", sp.limit(closed, r, sp.oo))

# S3
Pg = sp.exp(-a * r**2)
ELg = -sp.Rational(1, 2) * sp.diff(r**2 * sp.diff(Pg, r), r) / r**2 / Pg - 1 / r
report("S3", ELg - (3 * a - 2 * a**2 * r**2 - 1 / r))

# S4 (3D Cartesian, generic positive Psi and Phi, generic V)
X, Y, Z, T, ET = sp.symbols("X Y Z T E_T", real=True)
P = sp.Function("P")(X, Y, Z)
Ph = sp.Function("Ph")(X, Y, Z, T)
V = sp.Function("V")(X, Y, Z)
crd = (X, Y, Z)
L3 = lambda g: sum(sp.diff(g, c, 2) for c in crd)
f = P * Ph
dPh = sp.Rational(1, 2) * L3(Ph) - (V - ET) * Ph
lhs = P * dPh
F = [sp.diff(sp.log(P), c) for c in crd]
EL = -sp.Rational(1, 2) * L3(P) / P + V
rhs = sp.Rational(1, 2) * L3(f) - sum(sp.diff(f * F[i], crd[i]) for i in range(3)) - (EL - ET) * f
report("S4", sp.expand(lhs - rhs))

# S5
kern = sp.integrate(sp.exp(sp.I * p * x - t * p**2 / 2), (p, -sp.oo, sp.oo)) / (2 * sp.pi)
report("S5", kern - (2 * sp.pi * t)**sp.Rational(-1, 2) * sp.exp(-x**2 / (2 * t)))

# S6
s, rho, mu, y, v = sp.symbols("s rho mu y v", positive=True)
ang = sp.integrate(sp.exp(y * rho * mu / s), (mu, -1, 1))
report("S6a angular", ang - s / (y * rho) * (sp.exp(y * rho / s) - sp.exp(-y * rho / s)))
radial = sp.integrate(sp.exp(-(y - rho)**2 / (2 * s)) - sp.exp(-(y + rho)**2 / (2 * s)), (y, 0, sp.oo))
report("S6b radial", radial - sp.sqrt(2 * sp.pi * s) * sp.erf(rho / sp.sqrt(2 * s)))
phi = (2 * sp.pi * s)**sp.Rational(-3, 2) * (2 * sp.pi * s / rho) * radial
report("S6c full", phi - sp.erf(rho / sp.sqrt(2 * s)) / rho)
report("S6d rho->0 limit", sp.limit(sp.erf(rho / sp.sqrt(2 * s)) / rho, rho, 0) - sp.sqrt(2 / (sp.pi * s)))

# S7
I7 = sp.integrate(1 / sp.sqrt(u * (tau - u)), (u, 0, tau))
report("S7a", I7 - sp.pi)
Veff0 = -sp.sqrt(2 / sp.pi) * sp.sqrt(tau) * I7 / tau
report("S7b", Veff0 + sp.sqrt(2 * sp.pi / tau))

# S8
report("S8", sp.integrate(4 * r**2 * (1 / r - 1 / d), (r, 0, d)) - sp.Rational(2, 3) * d**2)

# S9
E, n = sp.symbols("E n")
solE = sp.solve(sp.Eq(sp.sqrt(-8 * E) * (2 * (n - 1) + 2), 4), E)
print("S9: solutions for E:", solE)
ok.append(any(sp.simplify(sl + 1 / (2 * n**2)) == 0 for sl in solE))

# S10
xx = sp.symbols("xx", positive=True)
crit = sp.solve(sp.diff(xx**2 / 2 - 2 * xx, xx), xx)
report("S10", (xx**2 / 2 - 2 * xx).subs(xx, crit[0]), -2)

# S11
w1s = sp.exp(-2 * r) / sp.pi
norm = sp.integrate(4 * sp.pi * r**2 * w1s, (r, 0, sp.oo))
report("S11 norm", norm, 1)
report("S11 <r>", sp.integrate(4 * sp.pi * r**3 * w1s, (r, 0, sp.oo)), sp.Rational(3, 2))
report("S11 <1/r>", sp.integrate(4 * sp.pi * r * w1s, (r, 0, sp.oo)), 1)
report("S11 wrong measure", sp.integrate(r * w1s, (r, 0, sp.oo)) / sp.integrate(w1s, (r, 0, sp.oo)), sp.Rational(1, 2))

# S12: abstract inner products, real symmetric A, normalised Phi0, chi orthogonal to Phi0
eps, A00, A0c, Acc, ncc = sp.symbols("epsilon A00 A0c Acc ncc", real=True)
num_mix = A00 + eps * A0c                       # <Phi0 + eps chi | A | Phi0>
den_mix = 1                                      # <Phi0 + eps chi | Phi0> = 1
num_v = A00 + 2 * eps * A0c + eps**2 * Acc
den_v = 1 + eps**2 * ncc
extrap = 2 * num_mix / den_mix - num_v / den_v
ser = sp.series(extrap, eps, 0, 2).removeO()
report("S12", ser - A00)

print("\nALL PASS" if all(ok) else "\nSOME FAILED", sum(ok), "/", len(ok))
