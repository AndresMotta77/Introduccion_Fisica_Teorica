"""
check_primitive_EL.py -- response to Gemini results audit, finding F1.2 (post hoc, 2026-11-27).

In control C-c (primitive weight with V = -1/max(r, eta)), pigs.local_energy and
predict_all.prim_pred both use the Coulomb local energy E_L = -alpha^2/2 + (alpha - 1)/r.
The local energy of the cut Hamiltonian H_eta is
    E_L,eta = -alpha^2/2 + alpha/r - 1/max(r, eta),
which differs from E_L only for r < eta, by 1/r - 1/eta >= 0. Because both sides of the
C-c comparison use the same E_L, the z-scores test the sampled end-bead distribution; they
do not give the mixed energy of H_eta. This script computes, with predict_all's own
primitive transfer matrix and estimator code, the mixed average of both local energies
for the two C-c runs, so the article can state both, and reports the size of the
difference. It does not rerun the sampler (the raw files keep block averages, not bead
positions).

What it would catch: a large difference that would change what C-c can be said to show.
What it would not catch: an error in the primitive transfer matrix itself (shared with
predict_all.py, checked there by doubling the nodes per panel).

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1.
"""
import numpy as np
import transfer as T
from predict_all import prim_matrix, BINS_FULL
from run_all import JOBS

print(f"{'run':<20}{'eta':>6}{'dtau':>7}{'T':>5}{'alpha':>7}   {'<E_L> (as run)':>15} {'<E_L,eta>':>12} {'diff':>10}"
      f"   {'m=24: <E_L,eta>':>16}")
for job in JOBS:
    if not job["name"].startswith("Cc_"):
        continue
    eta, dtau, Tt, alpha = job["eta"], job["dtau"], job["T"], job["alpha"]
    M = int(round(Tt/dtau)); M += M % 2
    res = []
    for m in (12, 24):
        r, w, A = prim_matrix(dtau, eta, m)
        uT = r*np.exp(-alpha*r)
        EL = -alpha**2/2 + (alpha - 1)/r
        ELeta = -alpha**2/2 + alpha/r - 1/np.maximum(r, eta)
        a = T.predictions(r, w, A, dtau, M, uT, EL, BINS_FULL)["E_mix"]
        b = T.predictions(r, w, A, dtau, M, uT, ELeta, BINS_FULL)["E_mix"]
        res.append((a, b))
    (a, b), (a24, b24) = res
    print(f"{job['name']:<20}{eta:>6}{dtau:>7}{Tt:>5}{alpha:>7}   {a:15.6f} {b:12.6f} {b - a:+10.2e}   {b24:16.6f}")
