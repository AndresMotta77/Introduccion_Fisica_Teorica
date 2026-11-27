"""Priority (a) / F-a: the project's UNMODIFIED sampler (code/pigs.run_chains, byte-identical copy)
on cases whose sampled density is known exactly, looking at x_0, x_M and the middle bead
SEPARATELY (the production outputs average the two ends, which could hide a one-sided error).

Case O: oscillator V = r^2/2, Psi_T = exp(-a r^2/2).  The path density is Gaussian; the auditor
builds its precision matrix per component from his own derivation of the KDR harmonic action,
   I(x,y) = tau (x^2 + x.y + y^2)/6 + tau^2/4,
   Q_slice = [[1/tau + tau/3, -1/tau + tau/6], [., 1/tau + tau/3]],  Q_00 += a, Q_MM += a,
and compares the exact covariance (Q^-1) with the sample covariance of the FINAL paths of many
independent chains (one sample per chain).  Settings with the segment l = 2 or 3 and M = 2, 4, 5->6
so that the right-end index bookkeeping (slices M-l+i) is exercised with l not dividing M.
Case H: hydrogen, dtau = 1/2, M = 4, alpha = 0.6, l = 3: final-path radial distributions of x_0,
x_4 and x_2 vs the project's predictor (verified independently in b_transfer.py), by a KS test, plus
x_0 vs x_4 two-sample KS.
Run: python e_moves_exact.py  (about 1-2 min)"""
import sys, math, time
import numpy as np
from scipy import stats
sys.path.insert(0, "/home/claude/audit_work/p003copy/code")
import pigs, transfer as T
from slice_weight import gl_rule, POT_HARMONIC, POT_COULOMB

def run_final(M, dtau, pot, trial, alpha, lseg, nchains, nwarm, seed, r0=1.0):
    gx, gw = gl_rule(16)
    rng = np.random.default_rng(seed)
    x0 = pigs.initial_paths(nchains, M, dtau, rng, r0=r0)
    seeds = np.array([seed*100003 + c for c in range(nchains)], dtype=np.uint64)
    outs, hists, accs, xs = pigs.run_chains(seeds, M, dtau, pot, 0.0, trial, alpha, lseg, nwarm,
                                            1, 1, gx, gw, 0.25, 40, x0)
    return xs, accs

def exact_cov(M, tau, a):
    Q = np.zeros((M + 1, M + 1))
    for k in range(M):
        Q[k, k] += 1/tau + tau/3; Q[k+1, k+1] += 1/tau + tau/3
        Q[k, k+1] += -1/tau + tau/6; Q[k+1, k] += -1/tau + tau/6
    Q[0, 0] += a; Q[M, M] += a
    return np.linalg.inv(Q)

t0 = time.time()
print("Case O: oscillator, exact Gaussian path covariance vs final paths of independent chains")
print(f"{'M':>3}{'dtau':>6}{'l':>3}{'chains':>8}  {'z var x0':>9}{'z var xM':>9}{'z var xmid':>11}{'z cov(x0,xM)':>13}{'z cov(x0,x1)':>13}{'z cov(xM-1,xM)':>15}")
for (M, dtau, l, a) in ((2, 1.0, 2, 0.7), (4, 0.5, 3, 0.4), (4, 1.0, 2, 1.5), (6, 0.5, 4, 0.7), (6, 0.5, 5, 0.3)):
    nch = 30000
    xs, accs = run_final(M, dtau, POT_HARMONIC, pigs.TRIAL_GAUSS, a, l, nch, 300, 11 + M + l)
    C = exact_cov(M, dtau, a)
    X = xs.transpose(0, 2, 1).reshape(-1, M + 1)          # (chains*3, M+1): components are independent
    n = X.shape[0]
    S = np.cov(X, rowvar=False)
    def zvar(i, j):
        # sd of a sample covariance of a Gaussian pair: sqrt((C_ii C_jj + C_ij^2)/n)
        return (S[i, j] - C[i, j])/math.sqrt((C[i, i]*C[j, j] + C[i, j]**2)/n)
    print(f"{M:>3}{dtau:>6}{l:>3}{nch:>8}  {zvar(0,0):9.2f}{zvar(M,M):9.2f}{zvar(M//2,M//2):11.2f}"
          f"{zvar(0,M):13.2f}{zvar(0,1):13.2f}{zvar(M-1,M):15.2f}")
print(f"   [{time.time()-t0:.0f}s]")

print("\nCase H: hydrogen, dtau = 1/2, M = 4, alpha = 0.6, l = 3 (right end redraws beads 2,3,4 from bead 1)")
M, dtau, alpha, l = 4, 0.5, 0.6, 3
nch = 20000
xs, accs = run_final(M, dtau, POT_COULOMB, pigs.TRIAL_EXP, alpha, l, nch, 400, 777)
R = np.linalg.norm(xs, axis=2)
r, w, A = T.build(dtau, R=25.0, panel=0.25, m=12)
sw = np.sqrt(w); u0 = r*np.exp(-alpha*r)
v = [sw*u0]
for k in range(M):
    v.append(A @ v[-1])
def cdf_from_nodes(dens_nodes):        # dens_nodes: probability per node (sum 1)
    order = np.argsort(r); cr = np.cumsum(dens_nodes[order])
    return lambda q: np.interp(q, r[order], cr)
p_end = v[0]*v[M]; p_end /= p_end.sum()
p_mid = v[M//2]**2; p_mid /= p_mid.sum()
for lab, data, p in (("x_0", R[:, 0], p_end), ("x_M", R[:, M], p_end), ("x_mid", R[:, M//2], p_mid)):
    ks = stats.kstest(data, cdf_from_nodes(p))
    pred_mean = np.sum(p*r)
    print(f"   {lab:<6} mean r = {data.mean():.4f} +- {data.std()/math.sqrt(nch):.4f} (exact {pred_mean:.4f}, "
          f"z = {(data.mean()-pred_mean)/(data.std()/math.sqrt(nch)):+.2f});  KS vs exact marginal: p = {ks.pvalue:.3f}")
ks2 = stats.ks_2samp(R[:, 0], R[:, M])
print(f"   two-sample KS x_0 vs x_M: p = {ks2.pvalue:.3f};  acceptance int {accs[:,0].sum()/accs[:,1].sum():.2f} end {accs[:,2].sum()/accs[:,3].sum():.2f}")
print(f"   [{time.time()-t0:.0f}s]")
