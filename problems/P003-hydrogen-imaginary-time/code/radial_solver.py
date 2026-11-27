"""
radial_solver.py -- independent radial reference for the 1s state (PLAN step 1.5, S07).

Solves -1/2 u'' - u/r = E u, u(0) = 0, u(R) = 0, on a uniform grid with second-order
central differences (tridiagonal symmetric eigenproblem), for h = R/N with
N = 2000, 4000, 8000, 16000, and Richardson-extrapolates in h^2 (two levels).
Nothing about the exact solution is used in the solver; the exact values are
printed only for comparison afterwards.

Outputs: E_1s, <r>, <1/r>, <r^2>, and the radial probability in the 0.25-bohr bins
used by the sampler's histogram, P_bin = int_bin u^2 dr / int u^2 dr.
Declared failure (before running): |E - (-1/2)| > 1e-8 or |<r> - 3/2| > 1e-6 after
extrapolation, or the bin probabilities differ from int_bin 4 r^2 e^{-2r} dr by more
than 1e-6.
What this would not catch: an error in the Hamiltonian itself (shared with every
other part of the project: H = -1/2 lap - 1/r in atomic units).

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1
"""
import json, os
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad

R = 40.0
BINS = np.arange(0.0, 10.0 + 1e-9, 0.25)


def solve(N):
    h = R/N
    r = h*np.arange(1, N)
    d = 1.0/h**2 - 1.0/r
    e = -0.5/h**2*np.ones(N - 2)
    E, U = eigh_tridiagonal(d, e, select="i", select_range=(0, 0))
    u = U[:, 0]
    u = u*np.sign(u.sum())
    # trapezoid (endpoints are zero) -> normalisation and moments, O(h^2)
    n = np.sum(u**2)*h
    p = u**2*h/n
    mom = dict(r=np.sum(p*r), invr=np.sum(p/r), r2=np.sum(p*r**2))
    # bin probabilities: integrate u^2 on each bin by trapezoid on the grid
    cdf = np.concatenate([[0.0], np.cumsum(0.5*(np.concatenate([[0.0], u[:-1]**2]) + u**2)*h)])/n
    rr = np.concatenate([[0.0], r])
    Pb = np.diff(np.interp(BINS, rr, cdf))
    return E[0], mom, Pb


def richardson(vals):
    """vals at h, h/2, h/4, h/8 with error series in h^2, h^4: two levels."""
    a = [(4*vals[i + 1] - vals[i])/3 for i in range(len(vals) - 1)]
    b = [(16*a[i + 1] - a[i])/15 for i in range(len(a) - 1)]
    return a, b


if __name__ == "__main__":
    Ns = [2000, 4000, 8000, 16000]
    res = [solve(N) for N in Ns]
    Es = [x[0] for x in res]
    print("N       E_1s               <r>              <1/r>            <r^2>")
    for N, (E, m, _) in zip(Ns, res):
        print(f"{N:<7} {E:.12f}  {m['r']:.12f}  {m['invr']:.12f}  {m['r2']:.12f}")
    out = {}
    for key, getter in (("E", lambda x: x[0]), ("r", lambda x: x[1]["r"]),
                        ("invr", lambda x: x[1]["invr"]), ("r2", lambda x: x[1]["r2"])):
        v = [getter(x) for x in res]
        a, b = richardson(v)
        out[key] = b[-1]
        print(f"Richardson {key:<5}: level1 {a[-1]:.12f}  level2 {b[-1]:.12f}  (change {b[-1]-b[-2]:.1e})")
    Pv = np.array([x[2] for x in res])
    a, b = richardson(list(Pv))
    Pb = b[-1]
    exact = {"E": -0.5, "r": 1.5, "invr": 1.0, "r2": 3.0}
    Pex = np.array([quad(lambda r: 4*r**2*np.exp(-2*r), lo, hi)[0] for lo, hi in zip(BINS[:-1], BINS[1:])])
    print()
    print("Comparison with the exact 1s values (used only here):")
    fail = False
    for k in exact:
        d = out[k] - exact[k]
        print(f"  {k:<5} {out[k]:.12f}  exact {exact[k]}  diff {d:+.1e}")
    fail |= abs(out["E"] + 0.5) > 1e-8 or abs(out["r"] - 1.5) > 1e-6
    dP = np.max(np.abs(Pb - Pex))
    print(f"  bin probabilities: max |P_solver - P_exact| = {dP:.1e} over {len(Pb)} bins")
    fail |= dP > 1e-6
    print("RESULT:", "FAIL" if fail else "PASS")
    os.makedirs("../results", exist_ok=True)
    json.dump(dict(E=out["E"], r=out["r"], invr=out["invr"], r2=out["r2"],
                   bins=BINS.tolist(), P_bin=Pb.tolist()),
              open("../results/radial_reference.json", "w"), indent=1)
