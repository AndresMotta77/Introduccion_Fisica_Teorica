"""
check2_radial_reference.py

Pilot check 2: an independent reference for the s-wave spectrum of hydrogen that
uses no path integral at all.

Units: Hartree atomic units. Radial equation for l = 0 with u(r) = r R(r):
    -(1/2) u''(r) - u(r)/r = E u(r),   u(0) = 0,  u(L) = 0.
Second-order central differences on a uniform grid r_j = j h, j = 1..N, h = L/(N+1),
giving a symmetric tridiagonal matrix diagonalised with scipy.linalg.eigh_tridiagonal.
The grid spacing is halved three times and the eigenvalues Richardson-extrapolated
assuming an h^2 leading error, which the script tests rather than assumes by printing
the ratio of successive differences (it should approach 4).

Also computed from the eigenvector, with the correct radial measure:
    <r>    = sum r u^2 / sum u^2         (exact 3/2 for 1s)
    <1/r>  = sum u^2 / r / sum u^2       (exact 1 for 1s; virial: <V> = 2E)
Mutant: the same average taken with |R|^2 dr instead of r^2 |R|^2 dr, which is what a
plot of density per unit volume read as a radial probability would give. It must
disagree with 3/2 (the analytic mutant value is 1/2).

The exact values E_n = -1/(2 n^2) are printed for comparison only; nothing in the
solver uses them.
"""
import sys
import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal

print("python", sys.version.split()[0], "| numpy", np.__version__, "| scipy", scipy.__version__)

L = 60.0


def solve(N, nev=3):
    h = L / (N + 1)
    r = h * np.arange(1, N + 1)
    diag = 1.0 / h**2 - 1.0 / r          # -(1/2)(-2/h^2) - 1/r
    off = -0.5 / h**2 * np.ones(N - 1)
    w, v = eigh_tridiagonal(diag, off, select="i", select_range=(0, nev - 1))
    return r, h, w, v


Ns = [1199, 2399, 4799, 9599]
rows = []
for N in Ns:
    r, h, w, v = solve(N)
    u = v[:, 0]
    norm = np.sum(u**2)
    mean_r = np.sum(r * u**2) / norm
    mean_inv_r = np.sum(u**2 / r) / norm
    R2 = (u / r)**2                       # |R|^2 up to normalisation
    mean_r_wrong = np.sum(r * R2) / np.sum(R2)
    rows.append((h, w, mean_r, mean_inv_r, mean_r_wrong))
    print(f"h={h:.5f}  E1s={w[0]:.9f}  E2s={w[1]:.9f}  E3s={w[2]:.9f}  <r>={mean_r:.7f}"
          f"  <1/r>={mean_inv_r:.7f}  <r>_wrong-measure={mean_r_wrong:.5f}")

print("\nconvergence ratios (E(h) - E(h/2)) / (E(h/2) - E(h/4)); 4 means h^2 behaviour")
for k in range(3):
    e = [row[1][k] for row in rows]
    ratios = [(e[i] - e[i + 1]) / (e[i + 1] - e[i + 2]) for i in range(len(e) - 2)]
    print(f"  level {k}: " + ", ".join(f"{x:.3f}" for x in ratios))

print("\nRichardson-extrapolated (h^2) from the two finest grids, vs exact -1/(2 n^2):")
for k in range(3):
    e1, e2 = rows[-2][1][k], rows[-1][1][k]
    ext = (4 * e2 - e1) / 3
    exact = -1 / (2 * (k + 1)**2)
    print(f"  n={k+1}: E_extrap={ext:.10f}  exact={exact:.10f}  diff={ext-exact:+.2e}")
mr1, mr2 = rows[-2][2], rows[-1][2]
print(f"  <r>_1s extrap={(4*mr2-mr1)/3:.8f}  exact=1.5")
mi1, mi2 = rows[-2][3], rows[-1][3]
E_ext = (4 * rows[-1][1][0] - rows[-2][1][0]) / 3
print(f"  <1/r>_1s extrap={(4*mi2-mi1)/3:.8f}  virial check <V>/E = {-(4*mi2-mi1)/3 / E_ext:.6f} (exact 2)")
print(f"  mutant <r> with |R|^2 dr measure: {rows[-1][4]:.5f}  (must not be 1.5; analytic 0.5) "
      f"-> rejected={abs(rows[-1][4]-1.5) > 0.1}")
print(f"\nbox check: E1s with L={L} vs L=30 at the finest h")
L_saved = L
L = 30.0
r, h, w, v = solve(4799)
print(f"  L=30: E1s={w[0]:.10f}, E2s={w[1]:.10f}, E3s={w[2]:.10f}  (2s, 3s more box-sensitive than 1s)")
L = L_saved
print("done")
