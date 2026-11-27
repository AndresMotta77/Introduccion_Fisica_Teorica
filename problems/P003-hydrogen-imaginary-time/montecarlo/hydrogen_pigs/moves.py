"""
Monte Carlo moves on an open path x_0, ..., x_M.

The sampled density is

    Pi(x_0 .. x_M)  ~  Psi_T(x_0) [ prod_k rho0(x_k, x_{k+1}) e^{-I(x_k, x_{k+1})} ] Psi_T(x_M).

Both moves redraw a run of consecutive beads from the FREE part of Pi (the product
of rho0 factors), which can be sampled exactly. Because the proposal density is that
free part, it cancels against the same factor in Pi, and the Metropolis acceptance
probability contains only what the proposal ignores:

    staging move (interior segment, both ends fixed)   min(1, exp(-dI))
    end move     (segment containing x_0 or x_M)        min(1, exp(-dI) Psi_T(new end)/Psi_T(old end))

where dI is the change of the summed slice action over the slices that changed.
This is detailed balance with respect to Pi; tests/test_moves_detailed_balance.py
checks it against the exact Gaussian marginals of the free particle and the
oscillator.

Each function updates `path` (shape (M+1, 3)) and `actions` (shape (M,), with
actions[k] = I(x_k, x_{k+1})) in place on acceptance and returns True if accepted.
`trial_path` and `trial_actions` are work arrays of shapes (seg+1, 3) and (seg,).
The order in which random numbers are drawn is part of the definition: changing it
changes every run (tests/test_regression.py pins it to the original code).
"""
import math
from numba import njit

from .rng import uniform, normal
from .slice_action import slice_action_between
from .trial import log_trial


@njit(cache=True)
def _norm(path, k):
    return math.sqrt(path[k, 0]*path[k, 0] + path[k, 1]*path[k, 1] + path[k, 2]*path[k, 2])


@njit(cache=True)
def staging_move(path, actions, n_slices, seg, dtau, potential, eta, gl_nodes, gl_weights,
                 state, trial_path, trial_actions):
    """Redraw the seg-1 interior beads of a random segment of seg slices.

    Levy construction of the free Brownian bridge between the fixed beads
    A = x_j and B = x_{j+seg}: bead i (i = 1 .. seg-1) is drawn given bead i-1 with
        mean     y_{i-1} + (B - y_{i-1}) / rem,
        variance dtau (rem - 1) / rem  per component,      rem = seg - i + 1,
    which is the exact conditional law of a free path pinned at both ends."""
    j = int(uniform(state)*(n_slices - seg + 1))      # first bead of the segment
    for c in range(3):
        trial_path[0, c] = path[j, c]
        trial_path[seg, c] = path[j + seg, c]
    for i in range(1, seg):
        rem = seg - i + 1                             # slices left to the fixed end
        var = dtau*(rem - 1)/rem
        sd = math.sqrt(var)
        for c in range(3):
            trial_path[i, c] = (trial_path[i - 1, c]
                                + (trial_path[seg, c] - trial_path[i - 1, c])/rem
                                + sd*normal(state))
    d_action = 0.0
    for i in range(seg):
        trial_actions[i] = slice_action_between(trial_path, i, i + 1, dtau, potential, eta,
                                                gl_nodes, gl_weights)
        d_action += trial_actions[i] - actions[j + i]
    if d_action <= 0.0 or uniform(state) < math.exp(-d_action):
        for i in range(1, seg):
            for c in range(3):
                path[j + i, c] = trial_path[i, c]
        for i in range(seg):
            actions[j + i] = trial_actions[i]
        return True
    return False


@njit(cache=True)
def end_move(path, actions, n_slices, seg, left, dtau, sqrt_dtau, potential, eta, trial, alpha,
             gl_nodes, gl_weights, state, trial_path, trial_actions):
    """Redraw the seg beads at one end of the path as a free random walk.

    left=True : beads x_0 .. x_{seg-1} are redrawn walking backwards from the fixed
                bead x_seg, each step N(0, dtau) per component.
    left=False: beads x_{M-seg+1} .. x_M are redrawn walking forwards from x_{M-seg}.
    The walk is the free part of Pi for those beads (rho0 integrates to one), so the
    acceptance is min(1, exp(-dI) Psi_T(new end)/Psi_T(old end))."""
    if left:
        for c in range(3):
            trial_path[seg, c] = path[seg, c]
        for i in range(seg - 1, -1, -1):
            for c in range(3):
                trial_path[i, c] = trial_path[i + 1, c] + sqrt_dtau*normal(state)
        d_action = 0.0
        for i in range(seg):
            trial_actions[i] = slice_action_between(trial_path, i, i + 1, dtau, potential, eta,
                                                    gl_nodes, gl_weights)
            d_action += trial_actions[i] - actions[i]
        r_new = math.sqrt(trial_path[0, 0]**2 + trial_path[0, 1]**2 + trial_path[0, 2]**2)
        r_old = _norm(path, 0)
    else:
        first = n_slices - seg                         # fixed bead x_{M-seg}
        for c in range(3):
            trial_path[0, c] = path[first, c]
        for i in range(1, seg + 1):
            for c in range(3):
                trial_path[i, c] = trial_path[i - 1, c] + sqrt_dtau*normal(state)
        d_action = 0.0
        for i in range(seg):
            trial_actions[i] = slice_action_between(trial_path, i, i + 1, dtau, potential, eta,
                                                    gl_nodes, gl_weights)
            d_action += trial_actions[i] - actions[first + i]
        r_new = math.sqrt(trial_path[seg, 0]**2 + trial_path[seg, 1]**2 + trial_path[seg, 2]**2)
        r_old = _norm(path, n_slices)
    log_ratio = log_trial(r_new, trial, alpha) - log_trial(r_old, trial, alpha) - d_action
    if log_ratio >= 0.0 or uniform(state) < math.exp(log_ratio):
        if left:
            for i in range(seg):
                for c in range(3):
                    path[i, c] = trial_path[i, c]
                actions[i] = trial_actions[i]
        else:
            first = n_slices - seg
            for i in range(1, seg + 1):
                for c in range(3):
                    path[first + i, c] = trial_path[i, c]
            for i in range(seg):
                actions[first + i] = trial_actions[i]
        return True
    return False
