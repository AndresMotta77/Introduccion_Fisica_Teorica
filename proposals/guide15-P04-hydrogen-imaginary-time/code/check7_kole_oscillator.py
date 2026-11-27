"""
check7_kole_oscillator.py

Reproduces Table I of Kole and De Raedt (arXiv:physics/0102015) for the harmonic
oscillator, from our own derivation of both approximants, as a check that the Jensen
(bridge-averaged) slice weight has been understood correctly before it is used for
hydrogen in the proposal.

Units hbar = M = omega = 1, V(x) = x^2/2, one dimension, m slices, beta = total
imaginary time, tau = beta/m. Cyclic path x_{m+1} = x_1.

Primitive (Trotter-Suzuki) approximant:
    Z_m = (m/(2 pi beta))^{m/2} int dx exp(-sum_n [ (m/(2 beta))(x_n - x_{n+1})^2 + (beta/m) V(x_n) ])
Jensen approximant (the slice weight averages V over the free Brownian bridge):
    bridge mean m_u = x + (u/tau)(x' - x), variance s_u = u(tau - u)/tau
    int_0^tau du E[x_u^2] = tau (x^2 + x x' + x'^2)/3 + tau^2/6
    so the slice exponent is -(tau/6)(x^2 + x x' + x'^2 + tau/2), tau = beta/m.
Both are Gaussian and circulant; with theta_k = 2 pi k/m,
    a_k(prim)   = (m/beta)(2 - 2 cos theta_k) + beta/m
    a_k(Jensen) = (m/beta)(2 - 2 cos theta_k) + (beta/(3m))(2 + cos theta_k),  constant beta^2/(12 m)
    ln Z = (m/2) ln(m/(2 pi beta)) + sum_k (1/2) ln(2 pi / a_k) [- beta^2/(12 m) for Jensen]
Energy E = -d ln Z / d beta by a centred finite difference (h = 1e-5).
Exact: E = (1/2) coth(beta/2).
Published Table I (as read from the arXiv text this session):
    beta  m    E_m       E exact   E^_m
    1     1    1.00000   1.08198   1.16668
    1     100  1.08197   1.08198   1.08199
    10    1    0.10000   0.50005   1.76667
    10    100  0.49942   0.50005   0.50064
Mutant: dropping the bridge-variance constant beta^2/(12 m) must spoil the m = 1 rows.
"""
import numpy as np


def lnZ(beta, m, kind, drop_const=False):
    th = 2 * np.pi * np.arange(m) / m
    lap = (m / beta) * (2 - 2 * np.cos(th))
    if kind == "prim":
        a = lap + beta / m
        c = 0.0
    else:
        a = lap + (beta / (3 * m)) * (2 + np.cos(th))
        c = 0.0 if drop_const else -beta**2 / (12 * m)
    return 0.5 * m * np.log(m / (2 * np.pi * beta)) + 0.5 * np.sum(np.log(2 * np.pi / a)) + c


def energy(beta, m, kind, **kw):
    h = 1e-5
    return -(lnZ(beta + h, m, kind, **kw) - lnZ(beta - h, m, kind, **kw)) / (2 * h)


table = [(1, 1, 1.00000, 1.08198, 1.16668), (1, 100, 1.08197, 1.08198, 1.08199),
         (10, 1, 0.10000, 0.50005, 1.76667), (10, 100, 0.49942, 0.50005, 0.50064)]
print(" beta    m   E_m(ours)  E_m(pub)   exact(ours) exact(pub)  Ehat(ours) Ehat(pub)   bracket?")
ok = True
for b, m, Ep, Xp, Hp in table:
    Em, Eh, ex = energy(b, m, "prim"), energy(b, m, "jensen"), 0.5 / np.tanh(b / 2)
    br = Em <= ex <= Eh
    good = abs(Em - Ep) < 6e-5 and abs(Eh - Hp) < 6e-5 and abs(ex - Xp) < 6e-5
    ok &= good
    print(f" {b:4d} {m:4d}   {Em:.5f}    {Ep:.5f}    {ex:.5f}     {Xp:.5f}     {Eh:.5f}    {Hp:.5f}    {br}  match={good}")
print("all rows reproduced to 5 decimals:", ok)
mut = energy(10, 1, "jensen", drop_const=True)
print(f"mutant (variance term dropped), beta=10, m=1: {mut:.5f} vs published 1.76667 -> rejected={abs(mut-1.76667) > 1e-3}")
print("convergence of both approximants at beta = 10:")
for m in (10, 30, 100, 300, 1000):
    print(f"  m={m:5d}  E_m={energy(10, m, 'prim'):.6f}  Ehat_m={energy(10, m, 'jensen'):.6f}  exact={0.5/np.tanh(5):.6f}"
          f"  (E_m+Ehat_m)/2={(energy(10, m, 'prim')+energy(10, m, 'jensen'))/2:.6f}")
