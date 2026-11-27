"""
check12_short_deck.py

The equations written for the five-minute deck (deck-short, 2026-10-05) that are not already covered by
checks 9-11. Atomic units unless stated.

  F1  psi_1s = e^{-r/a0}/sqrt(pi a0^3) is normalised in three dimensions and solves
      -(hbar^2/2mu) lap psi - (e^2/r) psi = E psi with E = -e^2/(2 a0), a0 = hbar^2/(mu e^2)  (Gaussian units)
  F2  13.6 eV: e^2/(2 a0) in eV from CODATA constants (scipy.constants)
  F3  imaginary-time decay: for a five-level spectrum, e^{-tau H} psi(0) divided by c0 e^{-tau E0} tends to phi_0,
      and -(1/tau) ln <Psi|e^{-tau H}|Psi> tends to E0 (numerical, tau up to 200)
  F4  the bead factor: with V = -1/r, e^{-dtau V} = e^{+dtau/r}, unbounded as r -> 0
"""
import numpy as np
import sympy as sp
from scipy import constants as C

ok = []
def report(name, passed, detail=""):
    print(f"{name}: {'pass' if passed else 'FAIL'} {detail}")
    ok.append(bool(passed))

r, a0, hbar, mu, e = sp.symbols("r a0 hbar mu e", positive=True)
psi = sp.exp(-r/a0)/sp.sqrt(sp.pi*a0**3)
norm = sp.integrate(4*sp.pi*r**2*psi**2, (r, 0, sp.oo))
report("F1 normalisation", sp.simplify(norm - 1) == 0)
lap = sp.diff(r**2*sp.diff(psi, r), r)/r**2
a0val = hbar**2/(mu*e**2)
Hpsi = (-(hbar**2)/(2*mu)*lap - e**2/r*psi).subs(a0, a0val)
E = -e**2/(2*a0val)
report("F1 eigenvalue equation", sp.simplify(Hpsi - E*psi.subs(a0, a0val)) == 0)

E_eV = C.physical_constants["Rydberg constant times hc in eV"][0]
report("F2 e^2/(2 a0) = 13.6 eV (infinite nuclear mass)", abs(E_eV - 13.6057) < 1e-3, f"({E_eV:.5f} eV)")

levels = np.array([-1/(2*n**2) for n in range(1, 6)])
c = np.array([0.6, 0.5, 0.4, 0.3, 0.2])
phis = np.eye(5)
good = True
for tau in [10.0, 50.0, 200.0]:
    state = (c*np.exp(-tau*levels)) @ phis
    ratio = state/(c[0]*np.exp(-tau*levels[0]))
    est = -np.log(np.sum(c**2*np.exp(-tau*levels)))/tau
    print(f"   tau = {tau:5.0f}: distance from phi_0 = {np.linalg.norm(ratio - phis[0]):.3e}, E estimate = {est:.6f}")
good = np.linalg.norm(ratio - phis[0]) < 1e-20 and abs(est - levels[0]) < 0.02
report("F3 decay to the ground state and energy estimate", good)

dtau = sp.symbols("dtau", positive=True)
V = -1/r
report("F4 bead factor", sp.simplify(sp.exp(-dtau*V) - sp.exp(dtau/r)) == 0 and sp.limit(sp.exp(dtau/r), r, 0, "+") == sp.oo)

print(f"\nALL PASS {sum(ok)} / {len(ok)}" if all(ok) else f"\nFAILURES: {len(ok) - sum(ok)} of {len(ok)}")
