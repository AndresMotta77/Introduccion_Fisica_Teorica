import numpy as np, transfer as T
for tau in (0.5, 0.125, 0.03125):
    r,w,A = T.build(tau, R=25.0, panel=0.25, m=12)
    for alpha in (0.8, 1.2):
        uT=r*np.exp(-alpha*r); EL=-alpha**2/2+(alpha-1)/r
        line=f"tau={tau} alpha={alpha}:"
        for Tt in (4,8,16,24,32):
            M=int(round(Tt/tau)); M+=M%2
            p=T.predictions(r,w,A,tau,M,uT,EL,np.arange(0,25.25,0.25))
            line+=f" T={Tt}: Emix-inf={p['E_mix']-p['E_mix_inf']:+.1e} rmid-inf={p['r_mid']-p['r_mid_inf']:+.1e};"
        print(line, f" E_mix_inf={p['E_mix_inf']:.6f} E_eig={p['E_eig']:.6f} r_mid_inf={p['r_mid_inf']:.5f} invr={p['invr_mid_inf']:.5f}")
