"""
run_spectrum.py -- part (c): eigenvalues of the radial operators K_l (l = 0, 1, 2)
of T_tau for hydrogen (D = 1/2, q = 1, atomic units), by symmetric Nystrom
discretisation on composite Gauss-Legendre panels over [0, R].

For each tau and each configuration it writes one JSON line with the top
eigenvalues of each K_l, the node counts of the corresponding eigenvectors
and Rayleigh quotients of the exact hydrogen states 1s, 2p, 3d.

Configurations (one parameter changed at a time from REF):
  REF : R=80, m=14 nodes/panel, nphi=192, nv=64
  G10 : m=10          G12 : m=12
  B60 : R=60          B70 : R=70
  F128: nphi=128      V48 : nv=48
Panel length P(tau) = min(0.5, 1.4 sqrt(tau)) (rounded so that R/P is an integer).

Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 run_spectrum.py [config ...]
"""
import sys, json, time
import numpy as np
from scipy.linalg import eigh
from slice_kernel import build_matrices, Coulomb

D = 0.5
TAUS = [0.5*2**(-k/2) for k in range(9)]          # 0.5 ... 0.03125
CONFIGS = {
    "REF":  dict(R=80, m=14, nphi=192, nv=64),
    "G10":  dict(R=80, m=10, nphi=192, nv=64),
    "G12":  dict(R=80, m=12, nphi=192, nv=64),
    "B60":  dict(R=60, m=14, nphi=192, nv=64),
    "B70":  dict(R=70, m=14, nphi=192, nv=64),
    "F128": dict(R=80, m=14, nphi=128, nv=64),
    "V48":  dict(R=80, m=14, nphi=192, nv=48),
}
NTOP = {0: 5, 1: 4, 2: 3}


def panel_length(tau, R):
    P = min(0.5, 1.4*np.sqrt(tau))
    return R/np.ceil(R/P)


def exact_u(l, r):
    # unnormalised exact hydrogen radial functions u = r R for 1s, 2p, 3d
    return {0: r*np.exp(-r), 1: r**2*np.exp(-r/2), 2: r**3*np.exp(-r/3)}[l]


def count_nodes(u):
    big = np.abs(u) > 1e-6*np.max(np.abs(u))
    s = np.sign(u[big])
    return int(np.sum(s[1:] != s[:-1]))


def run(tau, name):
    c = CONFIGS[name]
    P = panel_length(tau, c["R"])
    t0 = time.time()
    r, w, mats, npairs = build_matrices(c["R"], P, c["m"], Coulomb(1.0), D, tau,
                                        nphi=c["nphi"], nv=c["nv"])
    tb = time.time() - t0
    N = len(r)
    res = dict(tau=tau, config=name, R=c["R"], panel=P, m=c["m"], nphi=c["nphi"],
               nv=c["nv"], N=N, npairs=int(npairs), eig={}, nodes={}, rayleigh={})
    sw = np.sqrt(w)
    for l in (0, 1, 2):
        k = NTOP[l]
        ev, vec = eigh(mats[l], subset_by_index=[N - k, N - 1])
        ev = ev[::-1]; vec = vec[:, ::-1]
        res["eig"][l] = [float(e) for e in ev]
        res["nodes"][l] = [count_nodes(vec[:, j]/sw) for j in range(k)]
        ut = sw*exact_u(l, r)
        res["rayleigh"][l] = float(ut @ mats[l] @ ut/(ut @ ut))
    res["t_build"] = tb
    res["t_total"] = time.time() - t0
    return res


if __name__ == "__main__":
    names = sys.argv[1:] or list(CONFIGS)
    with open("../out/spectrum.jsonl", "a") as fh:
        for name in names:
            for tau in TAUS:
                res = run(tau, name)
                fh.write(json.dumps(res) + "\n"); fh.flush()
                E = {l: [-np.log(x)/tau for x in res["eig"][l]] for l in (0, 1, 2)}
                print(f"{name:5s} tau={tau:.6f} N={res['N']:5d} pairs={res['npairs']:7d} "
                      f"t={res['t_total']:6.1f}s  E0={E[0][:3]} E1={E[1][:2]} E2={E[2][:1]} "
                      f"nodes={res['nodes']}", flush=True)
