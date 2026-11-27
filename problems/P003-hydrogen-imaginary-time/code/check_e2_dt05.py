"""
check_e2_dt05.py -- added after E2 (alpha = 1.2, dtau = 1/2, T = 16) gave middle-bead
z = -3.25 (r), +2.78 (1/r), -2.84 (r^2), and check_warmup.py showed it is not a warm-up
effect. Not pre-registered. Same setting, new seed, four times the measured sweeps.
If the offset (-0.020 in <r>_mid) is real it appears here at about 6 sigma.
Declared failure: |z| > 3 for <r>_mid.
"""
import json
import numpy as np, pigs
pred = json.load(open("../results/predictions.json"))["runs"]["E2_a1.2_dt0.5"]
res = pigs.simulate(0.5, 16.0, 1.2, nchains=64, nwarm=2000, nblocks=600, bsize=100, seed=9999,
                    lseg_time=1.0)
for q, key in ((0, "E_mix"), (1, "r_end"), (2, "r_mid"), (3, "invr_mid"), (4, "r2_mid")):
    m, s = pigs.chain_stats(res["outs"], q)
    print(f"{key:<9} MC = {m:.5f} +- {s:.1e}   predicted = {pred[key]:.5f}   z = {(m-pred[key])/s:+.2f}")
print("blocking r_mid:", [(L, f"{e:.1e}") for L, e in pigs.blocking_curve(res["outs"], 2)])
