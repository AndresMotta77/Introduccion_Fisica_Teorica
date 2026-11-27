import time, numpy as np, pigs
for lt in (0.5, 1.0, 2.0, 4.0):
    t0=time.time()
    res = pigs.simulate(0.0625, 16.0, 0.8, nchains=32, nwarm=400, nblocks=40, bsize=50, seed=3, lseg_time=lt)
    el=time.time()-t0
    a=res['accs'].sum(0)
    E,dE = pigs.chain_stats(res['outs'],0); rm,drm = pigs.chain_stats(res['outs'],2)
    # per-sweep variance estimate from block of 1 stored block is not per sweep; use effective:
    print(f"lt={lt} l={res['lseg']} t={el:.1f}s acc_int={a[0]/a[1]:.2f} acc_end={a[2]/a[3]:.2f} "
          f"dE={dE:.2e} eff_E={1/(dE**2*el):.3g} drm={drm:.2e} eff_r={1/(drm**2*el):.3g}  E={E:.5f} rm={rm:.4f}")
