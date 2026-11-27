"""Quadrature error of the project's slice_action as a function of rho = |x|/sqrt(D dtau)
across the grading threshold rho = 0.4 (the project's check only tested rho <= 0.14 and
'typical' pairs).  Reference: auditor's adaptive u-quadrature (validated against mpmath
in a2_worst_pair.py).  Also: the effect of that error on E_mix is bounded below."""
import sys, math
import numpy as np
sys.path.insert(0, "/home/claude/audit_work/scripts")
from audit_common import PROJ_CODE, I_quad_u
sys.path.insert(0, PROJ_CODE)
from slice_weight import slice_action, gl_rule, POT_COULOMB
gx, gw = gl_rule(16)
rng = np.random.default_rng(3)
for tau in (0.5, 0.125, 0.03125):
    L = math.sqrt(0.5*tau)
    print(f"tau={tau}")
    for rho in (0.2, 0.39, 0.41, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0):
        e = []
        for _ in range(30):
            x = rng.normal(size=3); x *= rho*L/np.linalg.norm(x)
            y = x + math.sqrt(tau)*rng.normal(size=3)
            e.append(abs(slice_action(*x, *y, tau, gx, gw, POT_COULOMB) - I_quad_u(x, y, tau)))
        print(f"   rho={rho:<5} max|dI| over 30 pairs = {max(e):.1e}")
