"""
check10_beamer_v3.py

Checks of the derivation steps added to the Beamer deck in its third revision (the
textbook solution written out, the r = 0 slides, the short-time step, the projection
formula, the discretised action, and the Coulomb slice). Atomic units unless stated.
Symbolic where the statement is an identity; numerical, with stated tolerances, where it
is an estimate or an integral. Fixed seeds.

  D1  u = f v with f = rho^{l+1} e^{-rho}: f'/f, f''/f as on the slide, and the radial equation
      u'' = [1 - rho0/rho + l(l+1)/rho^2] u becomes rho v'' + 2(l+1-rho) v' + [rho0 - 2(l+1)] v = 0
  D2  the power series gives (j+1)(j+2l+2) c_{j+1} = [2(j+l+1) - rho0] c_j  (coefficients of rho^j, j = 0..5)
  D3  large-j ratio: j c_{j+1}/c_j -> 2, and the e^{2 rho} series has ratio 2/(j+1)
  D4  termination: rho0 = 2n gives kappa = 1/n and E = -1/(2n^2); the terminated v for (n,l) = (2,0), (3,0),
      (3,1) gives u that solves the radial equation
  D5  <V>_1s = -int 4 e^{-2r} r dr = -1
  D6  the identity 1/(8 r^2) - 1/r + 2 = (1/(2 sqrt2 r) - sqrt2)^2
  D7  Hardy's inequality int |grad psi|^2 >= (1/4) int |psi|^2/r^2 for 1s, a Gaussian, and 2s (radial integrals),
      and <H> >= -2 for the same functions
  D8  short-time factorisation: ||e^{-i eps (A+B)} - e^{-i eps A} e^{-i eps B}|| ~ eps^2, and the symmetric
      splitting ~ eps^3 (random Hermitian 6x6 matrices, slopes on a log-log fit)
  D9  projection: -(1/beta) ln sum |c_n|^2 e^{-beta E_n} - E0 + ln|c0|^2/beta = O(e^{-beta Delta}/beta)
      (hydrogen-like levels, numerical)
  D10 product of symmetric primitive slice weights = (2 pi dtau)^{-3N/2} e^{-S_N} with half weights on the end
      beads; Metropolis Delta S for one interior bead equals the difference of S_N (random chain)
  D11 Gaussian average E[1/|y|] = erf(|x|/sqrt(2s))/|x| (quadrature in spherical coordinates), and the bound
      erf(a)/|x| <= sqrt(2/(pi s))
  D12 the angle substitution: int_0^dtau sqrt(2 dtau/(pi u (dtau-u))) du = sqrt(2 pi dtau) (symbolic and quadrature);
      the diagonal averaged potential at r = 0 is -sqrt(2 pi/dtau)
"""
import numpy as np
import sympy as sp
from scipy import integrate, special, linalg

ok = []


def report(name, passed, detail=""):
    print(f"{name}: {'pass' if passed else 'FAIL'} {detail}")
    ok.append(bool(passed))


# D1 -------------------------------------------------------------------------------
rho, rho0 = sp.symbols("rho rho0", positive=True)
l = sp.symbols("l", nonnegative=True)
v = sp.Function("v")
f = rho**(l + 1) * sp.exp(-rho)
report("D1 f'/f", sp.simplify(sp.diff(f, rho)/f - ((l + 1)/rho - 1)) == 0)
report("D1 f''/f", sp.simplify(sp.diff(f, rho, 2)/f - (1 - 2*(l + 1)/rho + l*(l + 1)/rho**2)) == 0)
u = f * v(rho)
radial = sp.diff(u, rho, 2) - (1 - rho0/rho + l*(l + 1)/rho**2) * u
target = rho*sp.diff(v(rho), rho, 2) + 2*(l + 1 - rho)*sp.diff(v(rho), rho) + (rho0 - 2*(l + 1))*v(rho)
report("D1 v equation", sp.simplify(radial * rho / f - target) == 0)

# D2 -------------------------------------------------------------------------------
c = sp.symbols("c0:8")
vser = sum(c[j]*rho**j for j in range(8))
lhs = sp.expand(rho*sp.diff(vser, rho, 2) + 2*(l + 1 - rho)*sp.diff(vser, rho) + (rho0 - 2*(l + 1))*vser)
good = True
for j in range(6):
    coeff = lhs.coeff(rho, j)
    rec = (j + 1)*(j + 2*l + 2)*c[j + 1] - (2*(j + l + 1) - rho0)*c[j]
    good &= sp.simplify(coeff - rec) == 0
report("D2 recursion, powers 0..5", good)

# D3 -------------------------------------------------------------------------------
jj = sp.symbols("j", positive=True)
ratio = (2*(jj + l + 1) - rho0)/((jj + 1)*(jj + 2*l + 2))
report("D3 j * ratio -> 2", sp.limit(jj*ratio, jj, sp.oo) == 2)
report("D3 e^{2 rho} ratio", sp.simplify((2**(jj + 1)/sp.factorial(jj + 1))/(2**jj/sp.factorial(jj)) - 2/(jj + 1)) == 0)

# D4 -------------------------------------------------------------------------------
r = sp.symbols("r", positive=True)
good = True
for n, ll in [(2, 0), (3, 0), (3, 1)]:
    nr = n - ll - 1
    kap = sp.Rational(1, n)
    cs = [sp.Integer(1)]
    for j in range(nr):
        cs.append(cs[-1]*(2*(j + ll + 1) - 2*n)/((j + 1)*(j + 2*ll + 2)))
    # the next coefficient vanishes
    nxt = (2*(nr + ll + 1) - 2*n)
    pr = kap*r
    uu = pr**(ll + 1)*sp.exp(-pr)*sum(cs[j]*pr**j for j in range(nr + 1))
    E = -kap**2/2
    res = sp.simplify(-sp.diff(uu, r, 2)/2 + (sp.Rational(ll*(ll + 1), 2)/r**2 - 1/r)*uu - E*uu)
    good &= (res == 0) and (nxt == 0) and (E == sp.Rational(-1, 2*n**2))
report("D4 terminated series solves the radial equation, E = -1/(2n^2)", good)

# D5 -------------------------------------------------------------------------------
report("D5 <V>_1s", sp.integrate(-4*sp.exp(-2*r)*r, (r, 0, sp.oo)) == -1)

# D6 -------------------------------------------------------------------------------
report("D6 square identity", sp.simplify(1/(8*r**2) - 1/r + 2 - (1/(2*sp.sqrt(2)*r) - sp.sqrt(2))**2) == 0)

# D7 -------------------------------------------------------------------------------
tests = {"1s": 2*sp.exp(-r), "gauss": sp.exp(-r**2/2), "2s": (1 - r/2)*sp.exp(-r/2)}
good_h, good_e = True, True
for name, R in tests.items():
    norm = sp.integrate(R**2*r**2, (r, 0, sp.oo))
    grad2 = sp.integrate(sp.diff(R, r)**2*r**2, (r, 0, sp.oo))   # radial states: |grad psi|^2 = R'^2
    inv2 = sp.integrate(R**2, (r, 0, sp.oo))
    inv1 = sp.integrate(R**2*r, (r, 0, sp.oo))
    hardy = sp.N((grad2 - inv2/4)/norm)
    H = sp.N((grad2/2 - inv1)/norm)
    print(f"   {name}: int|grad|^2 - (1/4) int |psi|^2/r^2 = {hardy:.6f} (norm 1), <H> = {H:.6f}")
    good_h &= hardy >= 0
    good_e &= H >= -2
report("D7 Hardy inequality on test functions", good_h)
report("D7 <H> >= -2 on test functions", good_e)

# D8 -------------------------------------------------------------------------------
rng = np.random.default_rng(11)
def herm(k):
    X = rng.normal(size=(k, k)) + 1j*rng.normal(size=(k, k))
    return (X + X.conj().T)/2
A, Bm = herm(6), herm(6)
eps = np.logspace(-3, -1.5, 6)
e1 = [np.linalg.norm(linalg.expm(-1j*e*(A + Bm)) - linalg.expm(-1j*e*A) @ linalg.expm(-1j*e*Bm), 2) for e in eps]
e2 = [np.linalg.norm(linalg.expm(-1j*e*(A + Bm)) - linalg.expm(-1j*e*Bm/2) @ linalg.expm(-1j*e*A) @ linalg.expm(-1j*e*Bm/2), 2) for e in eps]
s1 = np.polyfit(np.log(eps), np.log(e1), 1)[0]
s2 = np.polyfit(np.log(eps), np.log(e2), 1)[0]
report("D8 simple splitting slope", abs(s1 - 2) < 0.05, f"(slope {s1:.3f})")
report("D8 symmetric splitting slope", abs(s2 - 3) < 0.05, f"(slope {s2:.3f})")

# D9 -------------------------------------------------------------------------------
levels = np.array([-1/(2*n**2) for n in range(1, 6)])
cn2 = np.array([0.8, 0.1, 0.05, 0.03, 0.02])
E0, Delta = levels[0], levels[1] - levels[0]
good = True
for beta in [10.0, 20.0, 40.0, 80.0]:
    lhs = -np.log(np.sum(cn2*np.exp(-beta*levels)))/beta
    rem = lhs - E0 + np.log(cn2[0])/beta
    bound = (np.sum(cn2[1:])/cn2[0])*np.exp(-beta*Delta)/beta
    print(f"   beta = {beta:5.1f}: remainder = {rem:.3e}, bound (sum|c_n/c_0|^2) e^(-beta Delta)/beta = {bound:.3e}")
    good &= (rem <= 0) and (abs(rem) <= bound*1.000001)
report("D9 projection remainder within O(e^{-beta Delta}/beta)", good)

# D10 ------------------------------------------------------------------------------
N, dtau = 8, 0.3
R = rng.normal(size=(N + 1, 3))
V = lambda x: -1/np.linalg.norm(x)
def logrhoP(a, b):
    return -np.sum((a - b)**2)/(2*dtau) - 1.5*np.log(2*np.pi*dtau) - dtau*(V(a) + V(b))/2
def SN(Rc):
    spring = sum(np.sum((Rc[k + 1] - Rc[k])**2)/(2*dtau) for k in range(N))
    pot = dtau*(0.5*V(Rc[0]) + sum(V(Rc[k]) for k in range(1, N)) + 0.5*V(Rc[N]))
    return spring + pot
lhs = sum(logrhoP(R[k], R[k + 1]) for k in range(N))
rhs = -1.5*N*np.log(2*np.pi*dtau) - SN(R)
report("D10 product of rho_P = (2 pi dtau)^(-3N/2) e^(-S_N)", abs(lhs - rhs) < 1e-12, f"(diff {lhs - rhs:.1e})")
k = 4
Rn = R.copy(); Rn[k] = R[k] + 0.2*rng.uniform(-1, 1, 3)
dS = (np.sum((R[k + 1] - Rn[k])**2) + np.sum((Rn[k] - R[k - 1])**2))/(2*dtau) \
     - (np.sum((R[k + 1] - R[k])**2) + np.sum((R[k] - R[k - 1])**2))/(2*dtau) + dtau*(V(Rn[k]) - V(R[k]))
report("D10 Metropolis Delta S", abs(dS - (SN(Rn) - SN(R))) < 1e-12, f"(diff {dS - (SN(Rn) - SN(R)):.1e})")

# D11 ------------------------------------------------------------------------------
good = True
for xm, s in [(0.3, 0.05), (1.0, 0.2), (0.1, 0.5), (2.0, 1.0)]:
    # y = x + sqrt(s) z; average of 1/|y| in spherical coordinates around x
    def integrand(rr, ct):
        y = np.sqrt(xm**2 + rr**2 + 2*xm*rr*ct)
        return (1/y)*np.exp(-rr**2/(2*s))*rr**2*2*np.pi/(2*np.pi*s)**1.5
    val, _ = integrate.dblquad(integrand, -1, 1, 0, 12*np.sqrt(s), epsabs=1e-11, epsrel=1e-10)
    formula = special.erf(xm/np.sqrt(2*s))/xm
    good &= abs(val - formula) < 1e-7 and formula <= np.sqrt(2/(np.pi*s))
    print(f"   |x| = {xm}, s = {s}: quadrature {val:.9f}, formula {formula:.9f}, bound {np.sqrt(2/(np.pi*s)):.6f}")
report("D11 Gaussian average of 1/|y| and its bound", good)

# D12 ------------------------------------------------------------------------------
# On (0, pi/2) sin(phi) and cos(phi) are positive; write them as positive symbols S, C so that the square root
# simplifies, and check separately that u = dtau S^2 gives dtau - u = dtau C^2 and du = 2 dtau S C dphi.
dt_, ph, S, C = sp.symbols("dtau phi S C", positive=True)
uu_phi = dt_*sp.sin(ph)**2
assert sp.simplify(dt_ - uu_phi - dt_*sp.cos(ph)**2) == 0
assert sp.simplify(sp.diff(uu_phi, ph) - 2*dt_*sp.sin(ph)*sp.cos(ph)) == 0
integrand_phi = sp.simplify(sp.sqrt(2*dt_/(sp.pi*(dt_*S**2)*(dt_*C**2)))*2*dt_*S*C)
symb = sp.integrate(integrand_phi, (ph, 0, sp.pi/2))
print(f"   integrand in phi: {integrand_phi}; integral: {sp.simplify(symb)}")
report("D12 symbolic substitution", sp.simplify(symb - sp.sqrt(2*sp.pi*dt_)) == 0)
good = True
for d in [0.05, 0.2, 0.5]:
    val, _ = integrate.quad(lambda uu: np.sqrt(2*d/(np.pi*uu*(d - uu))), 0, d, limit=200)
    good &= abs(val - np.sqrt(2*np.pi*d)) < 1e-8
    veff0 = -val/d
    print(f"   dtau = {d}: integral {val:.10f}, sqrt(2 pi dtau) {np.sqrt(2*np.pi*d):.10f}, V_eff(0) {veff0:.6f}")
    good &= abs(veff0 + np.sqrt(2*np.pi/d)) < 1e-7
report("D12 quadrature and V_eff(0) = -sqrt(2 pi/dtau)", good)

print(f"\nALL PASS {sum(ok)} / {len(ok)}" if all(ok) else f"\nFAILURES: {len(ok) - sum(ok)} of {len(ok)}")
