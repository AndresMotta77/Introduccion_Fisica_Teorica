import time, numpy as np
from scipy.linalg import eigh
from slice_kernel import build_matrices, Coulomb
D=0.5
for (tau,R,panel,m,nphi,nv) in [(0.125,60,0.5,10,128,48)]:
    t0=time.time()
    r,w,mats,npairs=build_matrices(R,panel,m,Coulomb(1.0),D,tau,nphi=nphi,nv=nv)
    t1=time.time()
    for l in (0,1,2):
        ev=eigh(mats[l],eigvals_only=True,subset_by_index=[len(r)-4,len(r)-1])[::-1]
        print(l, -np.log(ev)/tau)
    print("N",len(r),"pairs",npairs,"build",t1-t0,"eig",time.time()-t1)
