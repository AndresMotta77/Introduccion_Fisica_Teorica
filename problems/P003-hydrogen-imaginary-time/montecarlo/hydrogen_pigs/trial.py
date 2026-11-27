"""
Trial functions Psi_T at the two ends of the path, and their local energies.

The ends of the open path carry Psi_T(x_0) and Psi_T(x_M). The mixed energy
estimator averages the local energy E_L = (H Psi_T)/Psi_T over the two end beads.

    TRIAL_EXP,   Psi_T = exp(-alpha r):
        -(1/2) lap Psi_T / Psi_T = -alpha^2/2 + alpha/r
        E_L (V = -1/r)           = -alpha^2/2 + (alpha - 1)/r
        (alpha = 1 is the exact ground state: E_L = -1/2 at every point.)

    TRIAL_GAUSS, Psi_T = exp(-alpha r^2/2):
        -(1/2) lap Psi_T / Psi_T = 3 alpha/2 - alpha^2 r^2/2
        E_L (V = r^2/2)          = 3 alpha/2 + (1 - alpha^2) r^2/2
        E_L (V = 0)              = 3 alpha/2 - alpha^2 r^2/2

For the primitive-weight control the Coulomb local energy (V = -1/r, not the cut-off
potential) is used, in the sampler and in the deterministic prediction alike, so the
two remain comparable; that control is about the divergence, not about this estimator.
The mixed energy of the cut Hamiltonian itself is computed deterministically in
code/check_primitive_EL.py (Gemini results audit, finding F1.2).
"""
from numba import njit

from .constants import TRIAL_EXP, POT_FREE


@njit(cache=True)
def log_trial(r, trial, alpha):
    """ln Psi_T at distance r from the nucleus."""
    if trial == TRIAL_EXP:
        return -alpha*r
    return -0.5*alpha*r*r


@njit(cache=True)
def local_energy(r, trial, alpha, potential):
    """E_L = (H Psi_T)/Psi_T at distance r (see the module docstring)."""
    if trial == TRIAL_EXP:
        return -0.5*alpha*alpha + (alpha - 1.0)/r
    if potential == POT_FREE:
        return 1.5*alpha - 0.5*alpha*alpha*r*r
    return 1.5*alpha + 0.5*(1.0 - alpha*alpha)*r*r
