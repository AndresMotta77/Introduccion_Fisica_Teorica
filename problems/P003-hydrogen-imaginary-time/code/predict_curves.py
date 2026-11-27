"""
predict_curves.py -- noise-free curves for the figures: E_mix at T -> infinity for
alpha = 0.8 and 1.2, E_eig, and the middle-bead <r>, <1/r> at T -> infinity, at the
nine S04 values dtau = 2^-1 ... 2^-5 (factor sqrt 2), plus the predicted radial
probability per bin at T -> infinity for dtau = 1/16. Writes ../results/curves.json.
Library versions: python 3.13, numpy 2.5.3, scipy 1.18.1
"""
import json
import numpy as np
import transfer as T

BINS_FULL = np.concatenate([np.arange(0.0, 10.0 + 1e-9, 0.25), [25.0]])
out = {"dtau": [], "E_eig": [], "E_mix_inf_0.8": [], "E_mix_inf_1.2": [],
       "r_mid_inf": [], "invr_mid_inf": [], "r2_mid_inf": []}
for k in range(9):
    dt = 0.5*2**(-k/2)
    r, w, A = T.build(dt, R=25.0, panel=0.25, m=12)
    for a in (0.8, 1.2):
        p = T.predictions(r, w, A, dt, 2, r*np.exp(-a*r), -a**2/2 + (a - 1)/r, BINS_FULL)
        out[f"E_mix_inf_{a}"].append(p["E_mix_inf"])
    out["dtau"].append(dt); out["E_eig"].append(p["E_eig"])
    out["r_mid_inf"].append(p["r_mid_inf"]); out["invr_mid_inf"].append(p["invr_mid_inf"])
    out["r2_mid_inf"].append(p["r2_mid_inf"])
    print(f"dtau={dt:.6f} E_eig={p['E_eig']:.9f} E_mix(0.8)={out['E_mix_inf_0.8'][-1]:.9f} "
          f"E_mix(1.2)={out['E_mix_inf_1.2'][-1]:.9f} <r>={p['r_mid_inf']:.7f} <1/r>={p['invr_mid_inf']:.7f}", flush=True)
json.dump(out, open("../results/curves.json", "w"), indent=1)
