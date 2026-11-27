"""Which reference is right for the worst 'near-nucleus' pairs of a_slice_action.py part 2:
the project's slice_action, the auditor's scipy quad, or mpmath (50 digits, tanh-sinh in theta)?"""
import sys, math
import numpy as np
import mpmath as mp
sys.path.insert(0, "/home/claude/audit_work/scripts")
from audit_common import PROJ_CODE, I_quad_u
sys.path.insert(0, PROJ_CODE)
from slice_weight import slice_action, gl_rule, POT_COULOMB
gx, gw = gl_rule(16)
mp.mp.dps = 30
def I_mp(x, y, tau):
    x = [mp.mpf(v) for v in x]; y = [mp.mpf(v) for v in y]; tau = mp.mpf(tau)
    def f(th):
        t = (1 - mp.cos(th))/2
        m = mp.sqrt(sum(((1-t)*a + t*b)**2 for a, b in zip(x, y)))
        bb = mp.sqrt(2*tau)*mp.sin(th)/2
        z = m/bb
        return mp.erf(z)/z if z > 0 else 2/mp.sqrt(mp.pi)
    L = mp.sqrt(tau/2)
    rx = mp.sqrt(sum(v*v for v in x))/L; ry = mp.sqrt(sum(v*v for v in y))/L
    pts = sorted(set([mp.mpf(0)] + [c*rx for c in (0.1, 0.3, 1, 3, 10) if c*rx < 1.5] + [mp.pi/2] +
                     [mp.pi - c*ry for c in (0.1, 0.3, 1, 3, 10) if c*ry < 1.5] + [mp.pi]))
    return -tau/mp.sqrt(2*tau)*mp.quad(f, pts)
rng = np.random.default_rng(271828)
worst = []
for tau in (0.5, 0.125):
    L = math.sqrt(0.5*tau)
    for _ in range(60):
        x = rng.normal(size=3); x *= L*10**rng.uniform(-5, 0)/np.linalg.norm(x)
        y = x + math.sqrt(tau)*rng.normal(size=3)
        p = slice_action(*x, *y, tau, gx, gw, POT_COULOMB); q = I_quad_u(x, y, tau)
        worst.append((abs(p - q), tau, x, y, p, q))
worst.sort(key=lambda w: -w[0])
for d, tau, x, y, p, q in worst[:4]:
    m = float(I_mp(x, y, tau))
    print(f"tau={tau} |x|/L={np.linalg.norm(x)/math.sqrt(tau/2):.2e} |y|={np.linalg.norm(y):.3f}: "
          f"project-mp = {p-m:+.1e}   auditorquad-mp = {q-m:+.1e}")
