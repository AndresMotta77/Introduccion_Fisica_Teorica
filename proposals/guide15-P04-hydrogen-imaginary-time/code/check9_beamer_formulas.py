"""
check9_beamer_formulas.py

Symbolic checks of formulas that appear in the Beamer deck and not in the proposal.
Atomic units unless stated.

  B1  R_10 = 2 e^{-r}, R_20 = (1/sqrt 2)(1 - r/2) e^{-r/2}, R_21 = (1/(2 sqrt 6)) r e^{-r/2}
      are normalised with the measure r^2 dr and solve the radial equation with E = -1/(2n^2)
  B2  <1/r>_{nl} = 1/n^2 for these states; virial <V> = 2E
  B3  Frobenius near r = 0 for l = 0: u = r + c2 r^2 + ... gives c2 = -1, so R'(0)/R(0) = -1 (cusp)
  B4  heuristic E(r) = hbar^2/(2 mu r^2) - e^2/r has its minimum at r = hbar^2/(mu e^2) = a0, with E = -e^2/(2 a0)
  B5  Wick rotation: with t = -i tau, i S/hbar -> -S_E/hbar for S = int dt [m xdot^2/2 - V], S_E = int dtau [m xdot^2/2 + V]
      (checked on a path written as x(t) = f(i t), i.e. x as a function of tau = i t)
  B6  free real-time kernel K0 = sqrt(m/(2 pi i hbar t)) exp(i m x^2/(2 hbar t)) solves i hbar dK/dt = -(hbar^2/2m) d2K/dx2
  B7  free imaginary-time kernel rho0 = sqrt(m/(2 pi hbar^2 b)) exp(-m x^2/(2 hbar^2 b)) solves d rho/d b = (hbar^2/2m) d2 rho/dx2
  B8  physical values: E_1 = -13.6057 eV (infinite nuclear mass), -13.5983 eV with the reduced mass; a0 = 0.529177 A
"""
import sympy as sp

r = sp.symbols("r", positive=True)
ok = []


def rep(name, expr, target=0):
    res = sp.simplify(expr - target)
    print(f"{name}: residual = {res}")
    ok.append(res == 0)


states = {(1, 0): 2*sp.exp(-r), (2, 0): (1 - r/2)*sp.exp(-r/2)/sp.sqrt(2), (2, 1): r*sp.exp(-r/2)/(2*sp.sqrt(6))}
for (n, l), R in states.items():
    rep(f"B1 norm n={n} l={l}", sp.integrate(R**2 * r**2, (r, 0, sp.oo)), 1)
    u = r*R
    E = sp.Rational(-1, 2*n**2)
    rep(f"B1 radial eq n={n} l={l}", -sp.diff(u, r, 2)/2 + (sp.Rational(l*(l+1), 2)/r**2 - 1/r)*u - E*u)
    inv = sp.integrate(R**2 * r, (r, 0, sp.oo))
    rep(f"B2 <1/r> n={n} l={l}", inv, sp.Rational(1, n**2))
    rep(f"B2 virial n={n} l={l}", -inv, 2*E)

c2, Esym = sp.symbols("c2 E")
u = r + c2*r**2
expr = sp.expand(sp.diff(u, r, 2) - (-2/r - 2*Esym)*u)
sol = sp.solve(sp.Eq(expr.coeff(r, 0), 0), c2)
print("B3: c2 =", sol)
ok.append(sol == [-1])

hbar, mu, e, rr = sp.symbols("hbar mu e r", positive=True)
Eh = hbar**2/(2*mu*rr**2) - e**2/rr
rmin = sp.solve(sp.diff(Eh, rr), rr)
print("B4: r_min =", rmin)
ok.append(len(rmin) == 1 and sp.simplify(rmin[0] - hbar**2/(mu*e**2)) == 0)
rep("B4 E_min", Eh.subs(rr, rmin[0]), -e**2/(2*hbar**2/(mu*e**2)))

t, tau, m = sp.symbols("t tau m", positive=True)
f = sp.Function("f")
V = sp.Function("V")
# integrand of i*S/hbar w.r.t. t, rewritten in tau = i t (so t = -i tau, dt = -i dtau)
x_of_t = f(sp.I*t)
L = m*sp.diff(x_of_t, t)**2/2 - V(x_of_t)
integrand_tau = (sp.I/hbar) * L * (-sp.I)          # dt = -i dtau
integrand_tau = integrand_tau.subs(t, -sp.I*tau)
target = -(m*sp.diff(f(tau), tau)**2/2 + V(f(tau)))/hbar
rep("B5 Wick rotation", sp.simplify(integrand_tau.doit() - target))

x = sp.symbols("x", real=True)
K0 = sp.sqrt(m/(2*sp.pi*sp.I*hbar*t))*sp.exp(sp.I*m*x**2/(2*hbar*t))
rep("B6 free real-time kernel", sp.I*hbar*sp.diff(K0, t) + hbar**2/(2*m)*sp.diff(K0, x, 2))
b = sp.symbols("b", positive=True)
rho0 = sp.sqrt(m/(2*sp.pi*hbar**2*b))*sp.exp(-m*x**2/(2*hbar**2*b))
rep("B7 free imaginary-time kernel", sp.diff(rho0, b) - hbar**2/(2*m)*sp.diff(rho0, x, 2))

Eh_eV = 27.211386245988
mp_me = 1836.15267343
print(f"B8: E_1 = {-Eh_eV/2:.4f} eV (infinite mass), {-Eh_eV/2/(1+1/mp_me):.4f} eV (reduced mass), a0 = 0.529177 A")
print("\nALL PASS" if all(ok) else "\nSOME FAILED", sum(ok), "/", len(ok))
