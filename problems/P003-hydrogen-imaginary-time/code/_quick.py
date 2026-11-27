import time, numpy as np
import pigs, transfer as T
from slice_weight import POT_COULOMB, POT_HARMONIC
t0=time.time()
res = pigs.simulate(0.25, 8.0, 0.8, nchains=4, nwarm=10, nblocks=2, bsize=5, seed=7)
print("compile+tiny", time.time()-t0)
for dtau,Tt in ((0.25,8.0),(0.0625,8.0)):
    t0=time.time()
    res = pigs.simulate(dtau, Tt, 0.8, nchains=32, nwarm=300, nblocks=40, bsize=50, seed=11)
    el=time.time()-t0
    E,dE = pigs.chain_stats(res['outs'],0); rm,drm = pigs.chain_stats(res['outs'],2)
    a=res['accs'].sum(0)
    print(f"dtau={dtau} M={res['M']} l={res['lseg']} time={el:.1f}s acc_int={a[0]/a[1]:.2f} acc_end={a[2]/a[3]:.2f}")
    print("  E_mix", E, dE, " r_mid", rm, drm)
    print("  blocking E:", [(L, f"{e:.2e}") for L,e in pigs.blocking_curve(res['outs'],0)])
    r,w,A = T.build(dtau, R=25.0, panel=0.25, m=12)
    p = T.predictions(r,w,A,dtau,res['M'], r*np.exp(-0.8*r), -0.32-0.2/r, np.arange(0,25.25,0.25))
    print("  predicted E_mix", p['E_mix'], " r_mid", p['r_mid'])
# oscillator
t0=time.time()
res = pigs.simulate(0.25, 8.0, 0.7, pot=POT_HARMONIC, trial=pigs.TRIAL_GAUSS, nchains=32, nwarm=300, nblocks=40, bsize=50, seed=5)
E,dE = pigs.chain_stats(res['outs'],0); r2,dr2 = pigs.chain_stats(res['outs'],4)
c = T.osc_predictions(0.25, 0.7, res['M'])
print("osc", time.time()-t0, E, dE, c['E_mix'], " r2_mid", r2, dr2, c['r2_mid'])
