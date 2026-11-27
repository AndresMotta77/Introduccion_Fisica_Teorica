"""F-e (perturbation at settings not pre-registered) and warm-up of middle-bead observables.
Uses the project's unmodified sampler (byte-identical copy of code/pigs.py) and predictor.
 P1: alpha = 0.6, dtau = 1/8, T = 12 (M = 96, l = 8)       P2: alpha = 0.8, dtau = 1/3, T = 8 (M = 24, l = 3)
 W : the E2 setting (alpha 1.2, dtau 1/2, T 16) started from the default compact path at r0 = 1 and
     from r0 = 4, no warm-up, block means of r_mid over the first 1000 sweeps (32 chains each).
Run: python f_perturb_warmup.py   (about 1 min)"""
import sys, math, time
import numpy as np
sys.path.insert(0, "/home/claude/audit_work/p003copy/code")
import pigs, transfer as T
from slice_weight import gl_rule, POT_COULOMB
t0 = time.time()
QN = ["E_mix", "r_end", "r_mid", "invr_mid", "r2_mid"]
for lab, dtau, Tt, alpha, nch, nb in (("P1", 0.125, 12.0, 0.6, 32, 30), ("P2", 1/3, 8.0, 0.8, 32, 60)):
    res = pigs.simulate(dtau, Tt, alpha, nchains=nch, nwarm=500, nblocks=nb, bsize=50, lseg_time=1.0, seed=424242)
    r, w, A = T.build(dtau, R=25.0, panel=0.25, m=12)
    M = res["M"]
    p = T.predictions(r, w, A, dtau, M, r*np.exp(-alpha*r), -alpha**2/2 + (alpha - 1)/r, np.arange(0, 25.25, 0.25))
    line = []
    for q in range(5):
        m, s = pigs.chain_stats(res["outs"], q)
        line.append(f"{QN[q]} {m:.5f}+-{s:.1e} (pred {p[QN[q]]:.5f}, z {(m-p[QN[q]])/s:+.2f})")
    print(f"{lab}: alpha={alpha} dtau={dtau:.4f} T={Tt} M={M} l={res['lseg']}\n   " + "\n   ".join(line), flush=True)
print(f"[{time.time()-t0:.0f}s]")
gx, gw = gl_rule(16)
M, dtau, alpha = 32, 0.5, 1.2
pred_rmid = None
r, w, A = T.build(dtau, R=25.0, panel=0.25, m=12)
p = T.predictions(r, w, A, dtau, M, r*np.exp(-alpha*r), -alpha**2/2 + (alpha - 1)/r, np.arange(0, 25.25, 0.25))
print(f"W: E2 setting, predicted r_mid = {p['r_mid']:.4f}; chain-averaged r_mid per block of 25 sweeps (no warm-up):")
for r0 in (1.0, 4.0):
    rng = np.random.default_rng(5)
    x0 = pigs.initial_paths(32, M, dtau, rng, r0=r0)
    seeds = np.array([99 + c for c in range(32)], dtype=np.uint64)
    outs, h, a, xs = pigs.run_chains(seeds, M, dtau, POT_COULOMB, 0.0, pigs.TRIAL_EXP, alpha, 2, 0, 40, 25,
                                     gx, gw, 0.25, 40, x0)
    tr = outs[:, :, 2].mean(axis=0); er = outs[:, :, 2].std(axis=0, ddof=1)/math.sqrt(32)
    print(f"   r0={r0}: blocks 1-8: " + " ".join(f"{v:.2f}" for v in tr[:8]) +
          f" | blocks 9-40 mean {tr[8:].mean():.3f} (block sd/sqrt32 ~ {er[8:].mean():.3f})", flush=True)
print(f"[{time.time()-t0:.0f}s]")
