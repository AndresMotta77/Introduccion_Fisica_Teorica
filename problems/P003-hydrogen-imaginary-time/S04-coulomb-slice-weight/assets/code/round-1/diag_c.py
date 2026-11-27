# diagnostic for the C1/C2 failures (kept and reported)
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre, spherical_in
from slice_kernel import radial_kernels, Coulomb, I_coulomb_gl, I_coulomb_quad
class Zero:
    def avg(self, a, b2): return np.zeros_like(a)
D=0.5
print("C1 diagnosis: free K_2 at r=0.01,r'=0.02 vs Bessel form 2 pi r r' rho0-prefactor * 2 i_2(z)")
for tau in (0.5,0.0625):
    a,b=0.01,0.02
    z=a*b/(2*D*tau)
    exact=[2*np.pi*a*b*np.exp(-(a*a+b*b)/(4*D*tau))/(4*np.pi*D*tau)**1.5*2*spherical_in(l,z) for l in (0,1,2)]
    K=radial_kernels(np.array([a]),np.array([b]),Zero(),D,tau,nphi=16,nv=48)
    xm,wm=leggauss(4000)
    rho0=np.exp(-(a*a+b*b-2*a*b*xm)/(4*D*tau))/(4*np.pi*D*tau)**1.5
    direct=[2*np.pi*a*b*np.sum(wm*eval_legendre(l,xm)*rho0) for l in (0,1,2)]
    for l in (0,1,2):
        print(f" tau={tau} l={l}: (C6) rel err {abs(K[l][0]/exact[l]-1):.1e}   direct-mu rel err {abs(direct[l]/exact[l]-1):.1e}   K_l/K_0={exact[l]/exact[0]:.1e}")
print("\nC2 diagnosis: nphi dependence of (C6) and of the direct side, tau=0.5, r=0.02, r'=0.05, l=0")
pot=Coulomb(1.0); tau=0.5; a,b=0.02,0.05
for nphi in (64,128,256,512):
    K=radial_kernels(np.array([a]),np.array([b]),pot,D,tau,nphi=nphi,nv=64)
    print(f" (C6) nphi={nphi:4d}: K0={K[0][0]:.15e}")
x=np.array([0,0,a]); 
for g in (0.0,1.5,3.1):
    xp=b*np.array([np.sin(g),0,np.cos(g)])
    print(f" I_V at gamma={g}: GL120={I_coulomb_gl(x,xp,D,1.0,tau,120):.15e} GL400={I_coulomb_gl(x,xp,D,1.0,tau,400):.15e} quad={I_coulomb_quad(x,xp,D,1.0,tau):.15e}")
