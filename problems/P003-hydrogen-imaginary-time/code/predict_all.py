"""
predict_all.py -- deterministic predictions for every pre-registered run, the
primitive-weight control down to eta = 1e-3, and the numbers for the comparison
with Kole and De Raedt's Table II. Writes ../results/predictions.json.

Coulomb runs: transfer.build(R=25, panel=0.25, m=12) (grid convergence in
check_transfer.out). Oscillator: closed forms (transfer.osc_predictions).
Primitive: free radial kernel times exp(-dtau (V(r)+V(r'))/2), V = -1/max(r, eta),
on a grid graded geometrically toward r = 0 so that r ~ eta is resolved; the
eigenvalue at each eta is checked by doubling the nodes per panel.

Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1
"""
import json, os, re
import numpy as np
from numpy.polynomial.legendre import leggauss
import transfer as T
from run_all import JOBS

BINS = np.arange(0.0, 10.0 + 1e-9, 0.25)
BINS_FULL = np.concatenate([BINS, [25.0]])        # last bin = overflow (r > 10)


def coulomb_pred(dtau, Tt, alpha, cache={}):
    if dtau not in cache:
        cache[dtau] = T.build(dtau, R=25.0, panel=0.25, m=12)
    r, w, A = cache[dtau]
    M = int(round(Tt/dtau)); M += M % 2
    uT = r*np.exp(-alpha*r)
    EL = -alpha**2/2 + (alpha - 1)/r
    p = T.predictions(r, w, A, dtau, M, uT, EL, BINS_FULL)
    return {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in p.items()}


def graded_grid(eta, R=25.0, m=12):
    """Panels: geometric from eta/50 up to 0.25, then uniform 0.25 to R, with an
    extra edge at eta so that the kink of V = -1/max(r, eta) is on a panel edge
    (run 1 without it: m=12 vs m=24 differed by 8.8e-5 at eta = 0.3)."""
    g = list(np.geomspace(eta/50, 0.25, int(np.ceil(np.log(0.25/(eta/50))/np.log(2))) + 1))
    edges = np.array(sorted(set([0.0] + g + list(np.arange(0.5, R + 1e-9, 0.25)) + [eta])))
    xg, wg = leggauss(m)
    lo = edges[:-1, None]; hi = edges[1:, None]
    r = (0.5*(hi - lo)*(xg[None, :] + 1) + lo).ravel()
    w = (0.5*(hi - lo)*wg[None, :]).ravel()
    return r, w


def prim_matrix(dtau, eta, m=12):
    r, w = graded_grid(eta, m=m)
    V = -1.0/np.maximum(r, eta)
    K = T.free_kernel0(r[:, None], r[None, :], dtau)*np.exp(-0.5*dtau*(V[:, None] + V[None, :]))
    sw = np.sqrt(w)
    return r, w, sw[:, None]*K*sw[None, :]


def prim_pred(dtau, eta, Tt, alpha, m=12):
    r, w, A = prim_matrix(dtau, eta, m)
    M = int(round(Tt/dtau)); M += M % 2
    uT = r*np.exp(-alpha*r)
    EL = -alpha**2/2 + (alpha - 1)/r
    p = T.predictions(r, w, A, dtau, M, uT, EL, BINS_FULL)
    return {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in p.items()}


if __name__ == "__main__":
    out = {"runs": {}, "primitive_sweep": [], "tableII": {}}
    for job in JOBS:
        name = job["name"]
        if name.startswith("Ca_"):
            p = T.osc_predictions(job["dtau"], job["alpha"], int(round(job["T"]/job["dtau"])))
            out["runs"][name] = {k: float(v) for k, v in p.items()}
        elif name.startswith("Cc_"):
            out["runs"][name] = prim_pred(job["dtau"], job["eta"], job["T"], job["alpha"])
        else:
            out["runs"][name] = coulomb_pred(job["dtau"], job["T"], job["alpha"])
        print(f"{name:<26} E_mix={out['runs'][name]['E_mix']:.8f}", flush=True)

    print("\nPrimitive weight with cutoff, dtau = 1/4: E_eig(eta) = -ln(lambda_0)/dtau")
    print("  eta       E_eig(m=12)        E_eig(m=24)        diff      eta*E_eig")
    for eta in (0.3, 0.1, 0.03, 0.01, 0.003, 0.001):
        e = []
        for m in (12, 24):
            r, w, A = prim_matrix(0.25, eta, m)
            lam, _ = T.top_eig(A, 1)
            e.append(-np.log(lam[0])/0.25)
        out["primitive_sweep"].append(dict(eta=eta, E_eig=e[0], E_eig_m24=e[1]))
        print(f"  {eta:<8} {e[0]:18.10f} {e[1]:18.10f} {e[1]-e[0]:+.1e}  {eta*e[0]:+.4f}")

    print("\nKole-De Raedt Table II comparison (Kole-De Raedt slice weight, D = 1/2):")
    print("  tau      E_eig = -ln(l0)/tau     E_eig + 1/2     E_td = -d ln(l0)/dtau   E_td + 1/2")
    for tau in (0.05, 0.025):
        vals = {}
        for f in (1.0, 0.99, 1.01):
            t = tau*f
            r, w, A = T.build(t, R=25.0, panel=0.25, m=12)
            lam, _ = T.top_eig(A, 1)
            vals[f] = np.log(lam[0])
        Eeig = -vals[1.0]/tau
        Etd = -(vals[1.01] - vals[0.99])/(0.02*tau)
        out["tableII"][str(tau)] = dict(E_eig=Eeig, E_td=Etd)
        print(f"  {tau:<8} {Eeig:.10f}       {Eeig+0.5:+.2e}       {Etd:.10f}        {Etd+0.5:+.2e}")
    json.dump(out, open("../results/predictions.json", "w"), indent=1)
    print("\nwritten ../results/predictions.json")
