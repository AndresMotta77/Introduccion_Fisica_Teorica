"""
run_all.py -- the pre-registered runs of protocol.md section 5.

Each job is written to ../results/raw/<name>.npz with its parameters, per-chain
block means (E_mix, r_end, r_mid, invr_mid, r2_mid), middle-bead histograms and
acceptance counts. Jobs already present are skipped, so the script can be
re-run after an interruption. Usage: python3 run_all.py [job-prefix ...]

Library versions: python 3.13, numpy 2.5.3, numba 0.68.1
"""
import os, sys, time, json
import numpy as np
import pigs
from slice_weight import POT_COULOMB, POT_HARMONIC

OUT = os.path.join(os.path.dirname(__file__), "..", "results", "raw")
os.makedirs(OUT, exist_ok=True)

JOBS = []
# C-a: oscillator positive control
for dt in (0.5, 0.125):
    JOBS.append(dict(name=f"Ca_osc_dt{dt}", dtau=dt, T=8.0, alpha=0.7, pot=POT_HARMONIC,
                     trial=pigs.TRIAL_GAUSS, nchains=32, nwarm=500, nblocks=80, bsize=50,
                     lseg_time=1.0, seed=101 + int(1/dt)))
# C-b: exact trial function
JOBS.append(dict(name="Cb_exact_dt0.125", dtau=0.125, T=8.0, alpha=1.0, nchains=16,
                 nwarm=200, nblocks=10, bsize=50, lseg_time=1.0, seed=201))
# C-c: primitive weight with cutoff
for eta in (0.3, 0.1):
    JOBS.append(dict(name=f"Cc_prim_eta{eta}", dtau=0.25, T=8.0, alpha=0.8,
                     pot=pigs.POT_PRIMITIVE, eta=eta, nchains=32, nwarm=500, nblocks=40,
                     bsize=50, lseg_time=1.0, seed=301 + int(100*eta)))
# E1: main sweep, alpha = 0.8
for k, dt in enumerate((0.5, 0.25, 0.125, 0.0625, 0.03125)):
    JOBS.append(dict(name=f"E1_a0.8_dt{dt}", dtau=dt, T=16.0, alpha=0.8, nchains=64,
                     nwarm=1000, nblocks=300, bsize=50, lseg_time=1.0, seed=1000 + k))
# E2: alpha = 1.2
for k, dt in enumerate((0.5, 0.25, 0.125, 0.0625)):
    JOBS.append(dict(name=f"E2_a1.2_dt{dt}", dtau=dt, T=16.0, alpha=1.2, nchains=64,
                     nwarm=1000, nblocks=300, bsize=50, lseg_time=1.0, seed=2000 + k))
# P: projection length
for k, TT in enumerate((8.0, 32.0)):
    JOBS.append(dict(name=f"P_a0.8_dt0.125_T{int(TT)}", dtau=0.125, T=TT, alpha=0.8,
                     nchains=64, nwarm=1000, nblocks=300, bsize=50, lseg_time=1.0,
                     seed=3000 + k))
# R: radial density (pure estimators), long segments
for k, dt in enumerate((0.25, 0.125, 0.0625)):
    JOBS.append(dict(name=f"R_a0.8_dt{dt}_T32", dtau=dt, T=32.0, alpha=0.8, nchains=64,
                     nwarm=1000, nblocks=200, bsize=50, lseg_time=4.0, seed=4000 + k))


def run(job):
    path = os.path.join(OUT, job["name"] + ".npz")
    if os.path.exists(path):
        print("skip", job["name"], flush=True)
        return
    kw = {k: v for k, v in job.items() if k != "name"}
    t0 = time.time()
    res = pigs.simulate(**kw)
    el = time.time() - t0
    a = res["accs"].sum(0)
    E, dE = pigs.chain_stats(res["outs"], 0)
    rm, drm = pigs.chain_stats(res["outs"], 2)
    np.savez_compressed(path, outs=res["outs"], hists=res["hists"], accs=res["accs"],
                        M=res["M"], lseg=res["lseg"], elapsed=el,
                        params=json.dumps(res["params"]))
    print(f"{job['name']:<26} M={res['M']:<5} l={res['lseg']:<4} {el:7.1f}s "
          f"acc_int={a[0]/max(a[1],1):.2f} acc_end={a[2]/a[3]:.2f} "
          f"E_mix={E:.6f}+-{dE:.1e} r_mid={rm:.4f}+-{drm:.1e}", flush=True)


if __name__ == "__main__":
    pref = sys.argv[1:]
    for job in JOBS:
        if not pref or any(job["name"].startswith(p) for p in pref):
            run(job)
    print("done", flush=True)
