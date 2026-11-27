"""
run_spectrum_small.py -- extension of part (c) to smaller tau for 1s, 2s, 2p only
(l = 0, 1), where the main study (tau >= 1/32) did not settle the order.
Box R = 40 suffices for 1s, 2s, 2p (main study: R=60 vs 80 changes them by
< 4e-15) but NOT for n = 3 states, which are therefore not reported from here.
Configurations (one change at a time from XREF):
  XREF: R=40, m=10, nphi=192, nv=64     XG12: m=12     XB30: R=30
  XF128: nphi=128                        XV48: nv=48
Overlap: XREF is also run at tau = 1/16 and 1/32 to compare with the main REF.
Writes ../out/spectrum_small.jsonl.  Same record format as run_spectrum.py.
Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 run_spectrum_small.py
"""
import json, time
import numpy as np
from scipy.linalg import eigh
from slice_kernel import build_matrices, Coulomb
from run_spectrum import panel_length, exact_u, count_nodes

D = 0.5
TAUS = [0.03125*2**(-k/2) for k in range(1, 7)]      # 0.0221 ... 0.00390625
CONF = {"XREF": dict(R=40, m=10, nphi=192, nv=64), "XG12": dict(R=40, m=12, nphi=192, nv=64),
        "XB30": dict(R=30, m=10, nphi=192, nv=64), "XF128": dict(R=40, m=10, nphi=128, nv=64),
        "XV48": dict(R=40, m=10, nphi=192, nv=48)}
NTOP = {0: 3, 1: 2}

def run(tau, name):
    c = CONF[name]; P = panel_length(tau, c["R"]); t0 = time.time()
    r, w, mats, npairs = build_matrices(c["R"], P, c["m"], Coulomb(1.0), D, tau, ls=(0, 1),
                                        nphi=c["nphi"], nv=c["nv"])
    N = len(r); sw = np.sqrt(w)
    res = dict(tau=tau, config=name, R=c["R"], panel=P, m=c["m"], nphi=c["nphi"], nv=c["nv"],
               N=N, npairs=int(npairs), eig={}, nodes={}, rayleigh={})
    for l in (0, 1):
        k = NTOP[l]
        ev, vec = eigh(mats[l], subset_by_index=[N - k, N - 1]); ev = ev[::-1]; vec = vec[:, ::-1]
        res["eig"][l] = [float(e) for e in ev]
        res["nodes"][l] = [count_nodes(vec[:, j]/sw) for j in range(k)]
        ut = sw*exact_u(l, r); res["rayleigh"][l] = float(ut @ mats[l] @ ut/(ut @ ut))
    res["t_total"] = time.time() - t0
    return res

if __name__ == "__main__":
    jobs = [(t, n) for n in CONF for t in TAUS] + [(1/16, "XREF"), (1/32, "XREF")]
    with open("../out/spectrum_small.jsonl", "a") as fh:
        for tau, name in jobs:
            res = run(tau, name); fh.write(json.dumps(res) + "\n"); fh.flush()
            E = {l: [-np.log(x)/tau for x in res["eig"][l]] for l in (0, 1)}
            print(f"{name:5s} tau={tau:.7f} N={res['N']:5d} t={res['t_total']:6.1f}s E0={E[0]} E1={E[1]} nodes={res['nodes']}", flush=True)
