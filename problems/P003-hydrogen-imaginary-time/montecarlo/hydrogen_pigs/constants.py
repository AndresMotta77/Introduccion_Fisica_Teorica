"""
Units, model codes and observable indices shared by the whole package.

Units
-----
Atomic units throughout: hbar = m_e = e = 1, lengths in bohr, energies in hartree,
imaginary time in hartree^-1. The Hamiltonian is H = -(1/2) lap + V, so the
diffusion constant of the free walk is D = 1/2 and a free step of length dtau has
variance 2 D dtau = dtau in each Cartesian component.

Model codes
-----------
The sampler is compiled with numba, which works best with plain integers, so the
potential and the trial function are selected by the integer codes below.
"""

D = 0.5                    # diffusion constant hbar^2 / (2 m) in atomic units

# --- potentials (what the slice action I(x, y) is built from) ------------------
POT_COULOMB = 0            # V = -1/r, Kole-De Raedt bridge-averaged action
POT_HARMONIC = 1           # V = r^2/2, same construction (positive control)
POT_PRIMITIVE = 2          # primitive action dtau (V(x) + V(y))/2 with V = -1/max(r, eta)
POT_FREE = 3               # V = 0 (used only by the tests of the moves)

POTENTIAL_NAMES = {POT_COULOMB: "coulomb", POT_HARMONIC: "harmonic",
                   POT_PRIMITIVE: "primitive", POT_FREE: "free"}

# --- trial functions at the two ends of the path --------------------------------
TRIAL_EXP = 0              # Psi_T = exp(-alpha r)       (hydrogen)
TRIAL_GAUSS = 1            # Psi_T = exp(-alpha r^2 / 2) (oscillator, free particle)

TRIAL_NAMES = {TRIAL_EXP: "exp(-alpha r)", TRIAL_GAUSS: "exp(-alpha r^2/2)"}

# --- observables recorded by the sampler (last axis of RunResult.block_means) ---
OBS_E_MIX = 0              # mixed energy  (E_L(x_0) + E_L(x_M)) / 2
OBS_R_END = 1              # (|x_0| + |x_M|) / 2      mixed estimator, NOT <r>
OBS_R_MID = 2              # |x_{M/2}|                pure estimator of <r>
OBS_INV_R_MID = 3          # 1/|x_{M/2}|              pure estimator of <1/r>
OBS_R2_MID = 4             # |x_{M/2}|^2              pure estimator of <r^2>
N_OBS = 5

OBSERVABLE_NAMES = ["E_mix", "r_end", "r_mid", "invr_mid", "r2_mid"]
