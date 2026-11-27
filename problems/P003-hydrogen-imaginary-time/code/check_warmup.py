"""
check_warmup.py -- added after analyze.out showed the middle-bead moments of
E2 (alpha=1.2, dtau=1/2) at z = -3.25, +2.78, -2.84 and of C-c (eta=0.3) at -2.3, -2.7,
all displaced toward the starting radius r ~ 1. Not pre-registered.
Test: for each run, the middle-bead <r> over the first and the second half of the
measured sweeps (chain means, independent chains), against the prediction.
A warm-up (initialisation) bias shows up as a first half farther from the prediction
than the second; an underestimated error would not depend on the half.
"""
import glob, json, os
import numpy as np
pred = json.load(open("../results/predictions.json"))
print(f"{'run':<26}{'z(r_mid) 1st half':>18}{'z(r_mid) 2nd half':>18}{'z(1/r) 1st':>12}{'z(1/r) 2nd':>12}")
for f in sorted(glob.glob("../results/raw/*.npz")):
    name = os.path.basename(f)[:-4]
    if name.startswith("Ca") or name.startswith("Cb"):
        continue
    o = np.load(f)["outs"]; nb = o.shape[1]; P = pred["runs"][name]
    out = []
    for q, key in ((2, "r_mid"), (3, "invr_mid")):
        for half in (slice(0, nb//2), slice(nb//2, nb)):
            cm = o[:, half, q].mean(axis=1)
            out.append((cm.mean() - P[key])/(cm.std(ddof=1)/np.sqrt(len(cm))))
    print(f"{name:<26}{out[0]:18.2f}{out[1]:18.2f}{out[2]:12.2f}{out[3]:12.2f}")
