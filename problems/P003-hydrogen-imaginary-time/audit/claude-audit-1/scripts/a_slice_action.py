"""F-b / priority (b): the Kole-De Raedt slice action checked three ways.
 1. Brownian bridges simulated directly (free walk W on a fine time grid, bridge = x + (u/tau)(y-x)
    + W_u - (u/tau) W_tau), int_0^tau 1/|Y_u| du per path by a midpoint rule in th, u = tau(1-cos th)/2; no Gaussian
    marginal formula used.  Compared with the project's slice_weight.slice_action.
 2. Auditor's direct u-quadrature of the erf formula (scipy quad) vs slice_action on 400 pairs
    (typical, one bead near nucleus, both near, far apart) at dtau = 1/2, 1/8, 1/32, 1/3.
 3. Uniform bound -I <= sqrt(2 pi dtau) and its equality at x = y = 0.
Run: python a_slice_action.py   (about 1-2 min)"""
import sys, time, math
import numpy as np
sys.path.insert(0, "/home/claude/audit_work/scripts")
from audit_common import PROJ_CODE, I_quad_u
sys.path.insert(0, PROJ_CODE)
from slice_weight import slice_action, gl_rule, POT_COULOMB

gx, gw = gl_rule(16)
def proj_I(x, y, tau):
    return slice_action(x[0], x[1], x[2], y[0], y[1], y[2], tau, gx, gw, POT_COULOMB)

rng = np.random.default_rng(271828)
print("1. Simulated Brownian bridges vs project slice_action (and vs auditor quad)")
cases = [(0.5, np.array([0.9, 0.3, -0.2]), np.array([0.2, -0.6, 0.5])),
         (0.25, np.array([0.03, 0.0, 0.02]), np.array([0.4, 0.3, 0.0])),    # bead near nucleus
         (0.125, np.array([1.5, 0.2, 0.0]), np.array([1.8, -0.1, 0.3])),
         (1.0/3.0, np.array([1e-9, 0.0, 0.0]), np.array([0.0, 1e-9, 0.0])),   # both on nucleus (r=0 exactly makes the project code raise ZeroDivisionError)
         (0.5, np.array([0.9, 0.3, -0.2]), np.array([0.2, -0.6, 0.5]))]   # case 1 repeated, new random numbers
nsteps, nbatch, bs = 1024, 40, 2500
# Bridges simulated on the time grid u_k = tau (1 - cos th_k)/2, th_k = (k + 1/2) pi / n (plus
# u = tau), free-walk increments N(0, du) per component, bridge = x + (u/tau)(y - x) + W_u - (u/tau) W_tau.
# int_0^tau du 1/|Y_u| = int_0^pi dth (tau sin th / 2) / |Y_u(th)|, midpoint rule in th
# (no end-point evaluation, so a bead on the nucleus is handled).
th = (np.arange(nsteps) + 0.5)*np.pi/nsteps
u = 0.5*(1 - np.cos(th))                       # in units of tau
jac = 0.5*np.sin(th)*np.pi/nsteps              # du/tau per node
grid = np.concatenate([[0.0], u, [1.0]])
for tau, x, y in cases:
    vals = []
    for b in range(nbatch):
        dW = rng.normal(size=(bs, nsteps + 1, 3))*np.sqrt(tau*np.diff(grid))[None, :, None]
        W = np.cumsum(dW, axis=1)              # W at u_1..u_n, and at tau (last)
        Wt = W[:, -1:, :]
        Y = x + u[None, :, None]*(y - x) + W[:, :-1, :] - u[None, :, None]*Wt
        inv = 1.0/np.linalg.norm(Y, axis=2)
        vals.append(-tau*(inv*jac[None, :]).sum(axis=1))
    vals = np.concatenate(vals)
    est, err = vals.mean(), vals.std(ddof=1)/math.sqrt(len(vals))
    k = nsteps//2
    var_mid = (W[:, k, 0] - u[k]*W[:, -1, 0]).var(); var_th = tau*u[k]*(1 - u[k])
    pI, qI = proj_I(x, y, tau), I_quad_u(x, y, tau)
    print(f"  tau={tau:.4f} |x|={np.linalg.norm(x):.3g} |y|={np.linalg.norm(y):.3g}: bridges {est:.6f} +- {err:.1e}"
          f"  project {pI:.6f}  auditor-quad {qI:.6f}  (bridge-proj)/err = {(est-pI)/err:+.2f}"
          f"  [bridge var at u={u[k]:.3f} tau: {var_mid:.4f} vs u(tau-u)/tau = {var_th:.4f}]")
    if np.linalg.norm(x) < 1e-6:
        print(f"     closed form at the nucleus -sqrt(2 pi tau) = {-math.sqrt(2*math.pi*tau):.6f}")

print("\n2. Auditor u-quadrature vs project slice_action, 100 pairs per dtau")
t0 = time.time()
for tau in (0.5, 1/3, 0.125, 0.03125):
    L = math.sqrt(0.5*tau)
    errs = {}
    for kind in ("typical", "near", "both near", "far"):
        e = []
        for _ in range(25):
            if kind == "typical":
                x = rng.normal(size=3); x *= rng.gamma(3, 0.5)/np.linalg.norm(x)
                y = x + math.sqrt(tau)*rng.normal(size=3)
            elif kind == "near":
                x = rng.normal(size=3); x *= L*10**rng.uniform(-5, 0)/np.linalg.norm(x)
                y = x + math.sqrt(tau)*rng.normal(size=3)
            elif kind == "both near":
                x = rng.normal(size=3)*0.1*L; y = rng.normal(size=3)*0.1*L
            else:
                x = rng.normal(size=3)*4; y = x + 3*math.sqrt(tau)*rng.normal(size=3)
            e.append(abs(proj_I(x, y, tau) - I_quad_u(x, y, tau)))
        errs[kind] = max(e)
    print(f"  tau={tau:.5f} " + "  ".join(f"{k}: {v:.1e}" for k, v in errs.items()))

print("\n3. Bound -I <= sqrt(2 pi tau) (=sqrt(pi tau/D)), equality at x=y=0")
for tau in (0.5, 0.125, 0.03125):
    z = np.array([1e-12, 0.0, 0.0])
    worst = -1e9
    for _ in range(2000):
        x = rng.normal(size=3)*10**rng.uniform(-4, 0.5); y = rng.normal(size=3)*10**rng.uniform(-4, 0.5)
        worst = max(worst, -proj_I(x, y, tau)/math.sqrt(2*math.pi*tau))
    print(f"  tau={tau}: -I(1e-12,1e-12)/bound = {-proj_I(z, z, tau)/math.sqrt(2*math.pi*tau):.15f}; "
          f"max over 2000 random pairs of -I/bound = {worst:.6f}")
print(f"elapsed {time.time()-t0:.0f}s")
