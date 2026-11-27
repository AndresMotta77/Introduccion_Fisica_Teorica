"""
check_bias_dt05.py -- is the +6e-4 offset of E1 at dtau = 1/2 and 1/4 a fluctuation?
Not pre-registered: added after E1(1/2) z = +1.27 and E1(1/4) z = +1.89 were seen.
Run: dtau = 1/2, T = 8 (M = 16), alpha = 0.8, 64 chains x 40000 measured sweeps,
new seed; compare with the deterministic prediction at the same (dtau, M).
Declared failure: |z| > 3.
"""
import numpy as np, pigs, transfer as T
res = pigs.simulate(0.5, 8.0, 0.8, nchains=64, nwarm=2000, nblocks=400, bsize=100, seed=777)
E, dE = pigs.chain_stats(res['outs'], 0)
r, w, A = T.build(0.5, R=25.0, panel=0.25, m=12)
p = T.predictions(r, w, A, 0.5, res['M'], r*np.exp(-0.8*r), -0.32 - 0.2/r, np.arange(0, 25.25, 0.25))
print(f"M={res['M']} E_mix MC = {E:.6f} +- {dE:.1e}   predicted = {p['E_mix']:.6f}   z = {(E-p['E_mix'])/dE:+.2f}")
for q, name in ((2, 'r_mid'), (3, 'invr_mid'), (1, 'r_end')):
    m, s = pigs.chain_stats(res['outs'], q)
    print(f"{name}: MC = {m:.5f} +- {s:.1e}   predicted = {p[name]:.5f}   z = {(m-p[name])/s:+.2f}")
print("blocking E:", [(L, f'{e:.2e}') for L, e in pigs.blocking_curve(res['outs'], 0)])
