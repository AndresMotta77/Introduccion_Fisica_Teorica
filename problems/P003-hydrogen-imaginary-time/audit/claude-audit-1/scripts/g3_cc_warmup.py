"""C-c (primitive, eta = 0.3; 2000 measured sweeps after 500 warm-up) middle-bead z-scores with the
first k blocks of 50 sweeps discarded: residual warm-up in the short control runs (F-g)."""
import json, math, numpy as np
pred = json.load(open("/home/claude/p003/results/predictions.json"))["runs"]
for name in ("Cc_prim_eta0.3", "Cc_prim_eta0.1"):
    o = np.load(f"/home/claude/p003/results/raw/{name}.npz")["outs"]
    for k in (0, 4, 10, 20):
        zs = []
        for q, key in ((2, "r_mid"), (3, "invr_mid"), (4, "r2_mid")):
            cm = o[:, k:, q].mean(axis=1)
            zs.append(f"{key} z={(cm.mean()-pred[name][key])/(cm.std(ddof=1)/math.sqrt(len(cm))):+.2f}")
        print(f"{name} discard first {k*50:>4} sweeps: " + "  ".join(zs))
