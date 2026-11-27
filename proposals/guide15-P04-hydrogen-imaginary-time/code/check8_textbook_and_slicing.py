"""
check8_textbook_and_slicing.py

Symbolic checks of the steps written out in Sections 2, 3 and 5 of the proposal
(textbook solution of the hydrogen atom, the division of the propagator, the
Kole-De Raedt slice weight). Hartree atomic units. Each line prints a residual that
must simplify to 0, or the stated value.

  T1  (1/r^2) d/dr (r^2 dR/dr) = u''/r for R = u/r
  T2  for u = rho^(l+1) e^(-rho) v(rho):
      u'' = rho^l e^(-rho) { [-2l-2+rho+l(l+1)/rho] v + 2(l+1-rho) v' + rho v'' }
  T3  substituting T2 in u'' = [1 - rho0/rho + l(l+1)/rho^2] u gives
      rho v'' + 2(l+1-rho) v' + [rho0 - 2(l+1)] v = 0
  T4  power-series recursion c_{j+1} = [2(j+l+1) - rho0] / [(j+1)(j+2l+2)] c_j
  T5  explicit states solve the radial equation with E = -1/(2n^2): 1s, 2s, 2p, 3s, 3d
  T6  <r> = [3n^2 - l(l+1)]/2 for those states; normalisation
  T7  sum_{l=0}^{n-1} (2l+1) = n^2
  T8  [V,[T,V]] f = |grad V|^2 f for T = -(1/2) Laplacian (3D, generic V, f); = 1/r^4 for V = -1/r
  T9  <1/r^4> in the 1s state diverges: int_eps^1 4 r^2 e^{-2r} r^{-4} dr ~ 4/eps
  T10 Brownian-bridge marginal: product of free kernels rho0(x,y;u) rho0(y,x';tau-u)/rho0(x,x';tau)
      is a Gaussian in y with mean x + (u/tau)(x'-x) and variance u(tau-u)/tau (1D)
  T11 int_0^tau du E[x_u^2] = tau (x^2 + x x' + x'^2)/3 + tau^2/6
  T12 continuum limit of the spring term: sum (x_{k+1}-x_k)^2/(2 dtau) with x_k = x(k dtau)
      -> (1/2) int xdot^2 dtau (leading order of the Taylor expansion)
"""
import sympy as sp

r, rho, l, rho0, t, u, tau, x, xp, y, eps = sp.symbols("r rho l rho0 t u tau x xp y epsilon", positive=True)
ok = []


def rep(name, expr, target=0):
    res = sp.simplify(sp.expand(expr - target))
    print(f"{name}: residual = {res}")
    ok.append(res == 0)


U = sp.Function("u")
R = U(r) / r
rep("T1", sp.diff(r**2 * sp.diff(R, r), r) / r**2 - sp.diff(U(r), r, 2) / r)

v = sp.Function("v")
uu = rho**(l + 1) * sp.exp(-rho) * v(rho)
claim = rho**l * sp.exp(-rho) * ((-2*l - 2 + rho + l*(l + 1)/rho) * v(rho) + 2*(l + 1 - rho) * sp.diff(v(rho), rho)
                                 + rho * sp.diff(v(rho), rho, 2))
rep("T2", sp.diff(uu, rho, 2) - claim)

ode = sp.diff(uu, rho, 2) - (1 - rho0/rho + l*(l + 1)/rho**2) * uu
target = rho**l * sp.exp(-rho) * (rho * sp.diff(v(rho), rho, 2) + 2*(l + 1 - rho) * sp.diff(v(rho), rho)
                                  + (rho0 - 2*(l + 1)) * v(rho))
rep("T3", ode - target)

j = sp.symbols("j", integer=True, nonnegative=True)
c = sp.Function("c")
# plug v = sum c_j rho^j: coefficient of rho^j gives (j+1)(j+2l+2) c_{j+1} - [2(j+l+1) - rho0] c_j = 0
J = sp.symbols("J", integer=True, nonnegative=True)
vpoly = sum(sp.Symbol(f"c{k}") * rho**k for k in range(6))
lhs = sp.expand(rho * sp.diff(vpoly, rho, 2) + 2*(l + 1 - rho) * sp.diff(vpoly, rho) + (rho0 - 2*(l + 1)) * vpoly)
for k in range(4):
    coeff = lhs.coeff(rho, k)
    pred = (k + 1)*(k + 2*l + 2) * sp.Symbol(f"c{k+1}") - (2*(k + l + 1) - rho0) * sp.Symbol(f"c{k}")
    rep(f"T4 (rho^{k})", coeff - pred)

states = {  # (n, l): unnormalised u(r)
    (1, 0): r * sp.exp(-r),
    (2, 0): r * (1 - r/2) * sp.exp(-r/2),
    (2, 1): r**2 * sp.exp(-r/2),
    (3, 0): r * (1 - 2*r/3 + 2*r**2/27) * sp.exp(-r/3),
    (3, 2): r**3 * sp.exp(-r/3),
}
for (n, L), us in states.items():
    E = sp.Rational(-1, 2*n**2)
    radial = -sp.Rational(1, 2)*sp.diff(us, r, 2) + (sp.Rational(L*(L + 1), 2)/r**2 - 1/r)*us - E*us
    rep(f"T5 n={n} l={L}", radial)
    mean_r = sp.integrate(r * us**2, (r, 0, sp.oo)) / sp.integrate(us**2, (r, 0, sp.oo))
    rep(f"T6 n={n} l={L} <r>", mean_r, sp.Rational(3*n**2 - L*(L + 1), 2))

n_ = sp.symbols("n", integer=True, positive=True)
rep("T7", sp.summation(2*sp.Symbol("ll") + 1, (sp.Symbol("ll"), 0, n_ - 1)), n_**2)

X, Y, Z = sp.symbols("X Y Z", real=True)
Vf = sp.Function("V")(X, Y, Z)
f = sp.Function("f")(X, Y, Z)
lap = lambda g: sum(sp.diff(g, q, 2) for q in (X, Y, Z))
Top = lambda g: -sp.Rational(1, 2) * lap(g)
TV = lambda g: Top(Vf * g) - Vf * Top(g)
dbl = Vf * TV(f) - TV(Vf * f)
grad2 = sum(sp.diff(Vf, q)**2 for q in (X, Y, Z))
rep("T8 [V,[T,V]] = |grad V|^2", dbl - grad2 * f)
Rr = sp.sqrt(X**2 + Y**2 + Z**2)
g2c = sum(sp.diff(-1/Rr, q)**2 for q in (X, Y, Z))
rep("T8 Coulomb |grad V|^2 = 1/r^4", g2c - 1/Rr**4)

I9 = sp.integrate(4 * r**2 * sp.exp(-2*r) / r**4, (r, eps, 1))
print("T9: leading behaviour as eps->0:", sp.limit(I9 * eps, eps, 0, "+"), "(times 1/eps) -> diverges")
ok.append(sp.limit(I9 * eps, eps, 0, "+") == 4)

g = lambda a, b, s: sp.exp(-(a - b)**2 / (2*s)) / sp.sqrt(2*sp.pi*s)
m_u = x + (u/tau)*(xp - x)
s_u = u*(tau - u)/tau
# compare exponents and prefactors separately (sympy does not simplify log(exp(...)) on its own)
expo_lhs = -(x - y)**2/(2*u) - (y - xp)**2/(2*(tau - u)) + (x - xp)**2/(2*tau)
expo_rhs = -(y - m_u)**2/(2*s_u)
rep("T10 bridge marginal, exponent", sp.together(expo_lhs - expo_rhs))
pref_lhs = sp.sqrt(2*sp.pi*tau) / (sp.sqrt(2*sp.pi*u) * sp.sqrt(2*sp.pi*(tau - u)))
pref_rhs = 1/sp.sqrt(2*sp.pi*s_u)
rep("T10 bridge marginal, prefactor", sp.simplify(pref_lhs/pref_rhs), 1)

I11 = sp.integrate(m_u**2 + s_u, (u, 0, tau))
rep("T11", I11, tau*(x**2 + x*xp + xp**2)/3 + tau**2/6)

h = sp.symbols("h", positive=True)
xf = sp.Function("x")
s0 = sp.Symbol("s")
diffq = sp.series(xf(s0 + h) - xf(s0), h, 0, 3).removeO()
leading = sp.expand(diffq**2 / (2*h)).coeff(h, 1)
rep("T12 spring term -> (1/2) xdot^2 dtau", leading - sp.Rational(1, 2)*sp.diff(xf(s0), s0)**2)

print("\nALL PASS" if all(ok) else "\nSOME FAILED", sum(ok), "/", len(ok))
