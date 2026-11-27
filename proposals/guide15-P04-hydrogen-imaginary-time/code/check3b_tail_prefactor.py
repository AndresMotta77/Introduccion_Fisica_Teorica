"""
check3b_tail_prefactor.py

Addendum to check 3, written after check 3 was run. check3_branching_tail.py is left
exactly as it was executed, and its output stands.

What check 3 found: the (ln W)^(-3) law holds (log-log slope about -3), but the
empirical tail of the naive case sits about 15-20 % below the prediction, and that of
the Gaussian guide approaches it from below. The prediction assumed the walker density
at the nucleus is rho(0) at both ends of the step. That is true for the start point R,
which is drawn from the dtau -> 0 density, but not for the end point R', whose density
is the start density pushed through the drift and convolved with the Gaussian move:
    rho'(0) = int d^3y rho(y) (2 pi dtau)^(-3/2) exp(-|c y|^2 / (2 dtau)),
with c = 1 for the naive move and c = 1 - 2 a dtau for the Gaussian-guide drift F = -2 a R.
Refined prediction:
    P(w > W) ~ (4 pi / 3) [rho(0) + rho'(0)] (dtau / (2 ln W))^3.
This script computes rho'(0) by quadrature, reads the counts saved by check 3, and
reports the refined ratio and the fitted log-log slope. It does not re-run any sampling.
A further correction of relative order 1/ln W (the other terms of ln w shift the
threshold) is not modelled; it is the expected residual.
"""
import numpy as np
from scipy import integrate

a_g = 8 / (9 * np.pi)
d = np.load("check3_branching_tail.npz")
L = d["thresholds"]


def rho_naive(r):
    return np.exp(-r) / (8 * np.pi)


Zg = 4 * np.pi * integrate.quad(lambda r: r**2 * np.exp(-a_g * r**2 - r), 0, np.inf)[0]


def rho_gauss(r):
    return np.exp(-a_g * r**2 - r) / Zg


def rho_end(rho, dtau, c):
    f = lambda r: 4 * np.pi * r**2 * rho(r) * (2 * np.pi * dtau)**-1.5 * np.exp(-(c * r)**2 / (2 * dtau))
    return integrate.quad(f, 0, np.inf)[0]


for key, rho, dt, c in [("naive_0.2", rho_naive, 0.2, 1.0), ("naive_0.1", rho_naive, 0.1, 1.0),
                        ("gauss_0.2", rho_gauss, 0.2, 1 - 2 * a_g * 0.2)]:
    arr = d[key]
    n, counts = arr[0], arr[1:-1]
    r0, r1 = rho(0.0), rho_end(rho, dt, c)
    print(f"{key}: rho(0) = {r0:.6f}, rho'(0) = {r1:.6f}, ratio rho'/rho = {r1/r0:.4f}")
    pe = counts / n
    pred_old = 2 * (4 * np.pi / 3) * r0 * (dt / (2 * L))**3
    pred_new = (4 * np.pi / 3) * (r0 + r1) * (dt / (2 * L))**3
    for l, c_, p, po, pn in zip(L, counts, pe, pred_old, pred_new):
        print(f"   ln W={l:3d}  count={int(c_):7d}  P_emp/P_old={p/po:6.3f}  P_emp/P_refined={p/pn:6.3f}"
              f"  (1/sqrt(count) = {1/np.sqrt(max(c_,1)):.2f})")
    sel = (L >= 3) & (L <= 10) & (counts > 0)
    slope = np.polyfit(np.log(L[sel]), np.log(pe[sel]), 1)[0]
    print(f"   fitted slope d ln P / d ln(ln W) over ln W in [3, 10]: {slope:.3f}  (law: -3)")
print("done")
