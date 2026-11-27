"""
check_transfer.py -- checks of transfer.py before it is used as a prediction.
(1) Coulomb: E_eig = -ln(lambda_0)/dtau against S04 Table 1 (R=80 reference grid).
(2) Oscillator: Nystrom E_eig and E_mix(M) for a Gaussian trial against the closed
    forms in transfer.osc_predictions (S03's kernel, derived independently).
(3) Grid: the hydrogen predictions used later (E_mix, r_mid) at m=12 vs m=16 and
    R=25 vs R=30.
Declared failure: (1) any |dE| > 1e-9; (2) any |dE| > 1e-9; (3) any change > 1e-7.
What this would not catch: an error in <V> shared with S04 (the slice formula).
"""
import time
import numpy as np
import transfer as T

S04 = {0.5: -0.478746265792, 0.25: -0.489649821005, 0.125: -0.495292262030,
       0.0625: -0.497972864787, 0.03125: -0.499163886400}
fail = False
print("(1) Coulomb eigenvalue energies vs S04 Table 1")
for tau, ref in S04.items():
    t0 = time.time()
    r, w, A = T.build(tau, R=25.0, panel=0.25, m=12)
    lam, _ = T.top_eig(A, 1)
    E = -np.log(lam[0])/tau
    d = E - ref
    fail |= abs(d) > 1e-9
    print(f"  tau={tau:<8} E_eig={E:.12f}  S04={ref:.12f}  diff={d:+.1e}  N={len(r)}  {time.time()-t0:.1f}s")

print("(2) Oscillator (3D, k=1): Nystrom vs closed form, trial a=0.7")
a = 0.7
for tau in (0.5, 0.125):
    r, w, A = T.build(tau, R=12.0, panel=0.25, m=12, kind="harmonic")
    uT = r*np.exp(-a*r**2/2)
    EL = 1.5*a + (1 - a**2)*r**2/2
    for M in (4, 16, 64):
        p = T.predictions(r, w, A, tau, M, uT, EL, np.arange(0, 12.25, 0.25))
        c = T.osc_predictions(tau, a, M)
        d1 = p["E_mix"] - c["E_mix"]; d2 = p["r2_mid"] - c["r2_mid"]; d3 = p["E_eig"] - c["E_eig"]
        fail |= max(abs(d1), abs(d2), abs(d3)) > 1e-9
        print(f"  tau={tau} M={M:<3} E_mix {p['E_mix']:.12f} vs {c['E_mix']:.12f} ({d1:+.1e});"
              f" r2_mid {d2:+.1e}; E_eig {p['E_eig']:.12f} vs {c['E_eig']:.12f} ({d3:+.1e})")

print("(3) Grid convergence of hydrogen predictions (alpha=0.8, T=16)")
alpha = 0.8
for tau in (0.5, 0.03125):
    M = int(round(16/tau))
    res = {}
    for name, kw in (("R25 m12", dict(R=25.0, m=12)), ("R25 m16", dict(R=25.0, m=16)),
                     ("R30 m12", dict(R=30.0, m=12))):
        r, w, A = T.build(tau, panel=0.25, **kw)
        uT = r*np.exp(-alpha*r)
        EL = -alpha**2/2 + (alpha - 1)/r
        res[name] = T.predictions(r, w, A, tau, M, uT, EL, np.arange(0, kw["R"] + 0.25, 0.25))
    for q in ("E_mix", "r_mid", "invr_mid", "E_eig"):
        b = res["R25 m12"][q]
        d = max(abs(res[k][q] - b) for k in res)
        fail |= d > 1e-7
        print(f"  tau={tau} {q:<9} {b:.10f}  max change {d:.1e}")
print("RESULT:", "FAIL" if fail else "PASS")
