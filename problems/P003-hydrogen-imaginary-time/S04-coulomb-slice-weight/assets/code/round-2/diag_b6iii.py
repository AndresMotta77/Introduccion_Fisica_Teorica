"""
diag_b6iii.py -- round 2 diagnostic for the one failing case of check_b.py B6(iii)
(x' = 1e-6 x, rel. difference 4.8e-12 between (B16) as coded in I_classical and
scipy quad).  Computes the exact value with mpmath (50 digits) in two independent
ways: the closed form (B16) in exact arithmetic, and tanh-sinh quadrature of
int_0^1 dt/|x + t(x'-x)|.  Then reports the error of each double-precision side.
Also shows the cancellation in S - delta and a cancellation-free rewriting
S - delta = 2(r r' + x.x')/(S + delta).
mpmath 1.3.0, numpy 2.5.3, scipy 1.18.1.  Run: python3 diag_b6iii.py
"""
import numpy as np, mpmath as mp
from scipy.integrate import quad
from slice_kernel import I_classical
mp.mp.dps = 50
D, q2, tt = 0.37, 1.9, 0.8
L = np.sqrt(D*tt)
x = L*np.array([1.2, 0.4, -0.3]); xp = 1e-6*x
# exact (in the double-precision inputs) via mpmath
X = [mp.mpf(float(v)) for v in x]; XP = [mp.mpf(float(v)) for v in xp]
dl = [b - a for a, b in zip(X, XP)]
r = mp.sqrt(sum(a*a for a in X)); rp = mp.sqrt(sum(b*b for b in XP)); d = mp.sqrt(sum(c*c for c in dl))
S = r + rp
closed_mp = mp.log((S + d)/(S - d))/d
quad_mp = mp.quad(lambda t: 1/mp.sqrt(sum((a + t*c)**2 for a, c in zip(X, dl))), [0, mp.mpf('0.9'), mp.mpf('0.999'), mp.mpf('0.99999'), 1])
print(f"mpmath closed form          = {mp.nstr(closed_mp, 25)}")
print(f"mpmath tanh-sinh quadrature = {mp.nstr(quad_mp, 25)}   (difference {mp.nstr(closed_mp - quad_mp, 3)})")
Icl = I_classical(x, xp, D, q2, tt)/(-q2*tt)
dq = quad(lambda t: 1/np.linalg.norm(x + t*(xp - x)), 0, 1, epsabs=0, epsrel=1e-13, limit=200)[0]
print(f"I_classical (double)  rel error vs exact = {float((Icl - closed_mp)/closed_mp):+.2e}")
print(f"scipy quad  (double)  rel error vs exact = {float((dq - closed_mp)/closed_mp):+.2e}")
Sd = np.linalg.norm(x) + np.linalg.norm(xp); dd = np.linalg.norm(xp - x)
print(f"S - delta in double = {Sd - dd:.17e}; exact = {mp.nstr(S - d, 17)}; rel error {float(((Sd - dd) - (S - d))/(S - d)):+.2e}")
alt = 2*(np.linalg.norm(x)*np.linalg.norm(xp) + x @ xp)/(Sd + dd)
print(f"2(r r' + x.x')/(S + delta) in double = {alt:.17e}; rel error {float((alt - (S - d))/(S - d)):+.2e}")
