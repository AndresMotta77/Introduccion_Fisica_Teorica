"""
hydrogen_exact.py -- exact hydrogen radial functions used in part (c)
(Rayleigh quotients in run_spectrum.py, and the comparison quantities
|psi_ns(0)|^2 and <r^-4>_nl used in the analysis).  Instead of citing a
table, each R_nl below is VERIFIED here symbolically to satisfy
    -(1/2)(R'' + 2R'/r) + l(l+1) R/(2 r^2) - R/r = E_n R,  E_n = -1/(2 n^2),
and to be normalised, int_0^inf R^2 r^2 dr = 1.  Also verifies the Kato cusp
relation R'(0) = -R(0) for s states (D=1/2, q=1: -q^2/(2D) = -1).

Library versions: python 3.13.18, sympy 1.14.0
Run (from this directory):  python3 hydrogen_exact.py
"""
import sympy as sp

r = sp.symbols('r', positive=True)    # [A] r > 0 (radial coordinate); stated in the text
R = {
    (1, 0): 2*sp.exp(-r),
    (2, 0): sp.sqrt(2)/2*(1 - r/2)*sp.exp(-r/2),
    (2, 1): r*sp.exp(-r/2)/(2*sp.sqrt(6)),
    (3, 0): 2/(3*sp.sqrt(3))*(1 - 2*r/3 + 2*r**2/27)*sp.exp(-r/3),
    (3, 1): 8/(27*sp.sqrt(6))*r*(1 - r/6)*sp.exp(-r/3),
    (3, 2): 4/(81*sp.sqrt(30))*r**2*sp.exp(-r/3),
}
for (n, l), Rf in R.items():
    E = sp.Rational(-1, 2*n*n)
    res = sp.simplify(-sp.Rational(1, 2)*(sp.diff(Rf, r, 2) + 2*sp.diff(Rf, r)/r)
                      + l*(l + 1)*Rf/(2*r**2) - Rf/r - E*Rf)
    norm = sp.simplify(sp.integrate(Rf**2*r**2, (r, 0, sp.oo)))
    # a wrong energy must fail the same test (shows it can fail)
    res_wrong = sp.simplify(-sp.Rational(1, 2)*(sp.diff(Rf, r, 2) + 2*sp.diff(Rf, r)/r)
                            + l*(l + 1)*Rf/(2*r**2) - Rf/r - 1.01*E*Rf)
    line = f"n={n} l={l}: ODE residual = {res}, norm = {norm}, wrong-E residual zero? {res_wrong == 0}"
    if l == 0:
        psi0sq = sp.simplify(Rf.subs(r, 0)**2/(4*sp.pi))
        cusp = sp.simplify(sp.diff(Rf, r).subs(r, 0)/Rf.subs(r, 0))
        line += f", |psi(0)|^2 = {psi0sq}, R'(0)/R(0) = {cusp}"
    else:
        rm4 = sp.nsimplify(sp.simplify(sp.integrate(Rf**2*r**2/r**4, (r, 0, sp.oo))))
        line += f", <r^-4> = {rm4} = {float(rm4):.10e}"
    print(line)
