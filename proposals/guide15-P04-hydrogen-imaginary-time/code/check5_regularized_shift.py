"""
check5_regularized_shift.py

Pilot check 5: the cost of curing the singularity by hand. Replace V = -1/r by the
truncated potential V_delta(r) = -1/max(r, delta). H_delta is regular, its primitive
discretisation is integrable, and its ground-state energy is not -1/2.

Claim tested (first-order perturbation theory, derived in the proposal):
    E_0(delta) + 1/2  =  int_0^delta 4 r^2 (1/r - 1/delta) e^{-2r} dr + O(delta^3)
                      =  (2/3) delta^2 + O(delta^3).
Reference: the same finite-difference radial solver as check 2 (u(0) = 0, L = 60,
two grids, Richardson extrapolation), independent of the perturbative formula.
Mutant: a shift linear in delta, (2/3) delta, must be rejected.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy import integrate

L = 60.0


def E0(delta, N):
    h = L / (N + 1)
    r = h * np.arange(1, N + 1)
    diag = 1.0 / h**2 - 1.0 / np.maximum(r, delta)
    off = -0.5 / h**2 * np.ones(N - 1)
    return eigh_tridiagonal(diag, off, select="i", select_range=(0, 0))[0][0]


print(" delta    E0(delta) [extrap]   shift = E0+1/2    first-order integral   (2/3)delta^2   ratio shift/(2/3 d^2)")
for delta in (0.4, 0.2, 0.1, 0.05, 0.025):
    e1, e2 = E0(delta, 9599), E0(delta, 19199)
    ext = (4 * e2 - e1) / 3
    first = integrate.quad(lambda r: 4 * r**2 * (1 / r - 1 / delta) * np.exp(-2 * r), 0, delta)[0]
    print(f" {delta:5.3f}   {ext:.10f}      {ext+0.5:.3e}        {first:.3e}            {2/3*delta**2:.3e}     {(ext+0.5)/(2/3*delta**2):.4f}")
d = 0.1
e = (4 * E0(d, 19199) - E0(d, 9599)) / 3
print(f"mutant: linear shift (2/3) delta = {2/3*d:.3e} vs measured {e+0.5:.3e} -> rejected={abs(e+0.5-2/3*d) > 10*abs(e+0.5-2/3*d*d)}")
print("grid order test (V_delta has a kink at r = delta; does Richardson with h^2 still apply?)")
for delta in (0.1, 0.025):
    Es = [E0(delta, N) for N in (4799, 9599, 19199, 38399)]
    dd = np.diff(Es)
    print(f"  delta={delta}: successive differences {', '.join(f'{x:.2e}' for x in dd)}; ratios "
          f"{', '.join(f'{x:.3f}' for x in dd[:-1] / dd[1:])} (4 means h^2)")
print("done")
