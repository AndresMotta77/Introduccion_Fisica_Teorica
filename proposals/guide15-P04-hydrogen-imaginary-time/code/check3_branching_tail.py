"""
check3_branching_tail.py

Pilot check 3: the one-step branching factor of diffusion Monte Carlo for hydrogen,
for three choices of guiding function. This is the DMC face of the same defect that
makes the primitive path-integral weight non-integrable.

Units: Hartree atomic units, E_0 = -1/2 used as the reference energy E_T.

One step, symmetric branching:
    ln w = -dtau * [ (E_L(R) + E_L(R')) / 2 - E_T ]
  naive      Psi_T = 1:                 E_L = V = -1/r;  R' = R + sqrt(dtau) chi;  R ~ Phi_0 ∝ e^{-r}
  cusp       Psi_T = exp(-u), u = alpha r + (1 - alpha) r/(1 + r), alpha = 0.8
             (inexact, but u'(0) = 1 so E_L is bounded);  R' = R + dtau F + sqrt(dtau) chi;  R ~ Psi_T Phi_0
  gauss      Psi_T = exp(-a r^2), a = 8/(9 pi) (variational optimum), no cusp, E_L = 3a - 2a^2 r^2 - 1/r
             R' = R + dtau F + sqrt(dtau) chi;  R ~ Psi_T Phi_0
R is drawn from the exact dtau -> 0 walker density (Phi_0 = e^{-r}/sqrt(pi) for the
ground state), so the check isolates the one-step factor from population dynamics.
The Metropolis accept/reject step of a production code is omitted here; see coverage note.

Prediction tested (derived in the proposal, recomputed here from the walker density):
for a walker density rho(0) > 0 at the nucleus and an E_L with a -1/r singularity,
    P(w > W) ~ 2 * (4 pi / 3) * rho(0) * (dtau / (2 ln W))^3      as W -> infinity,
the factor 2 counting the two endpoints of the step. A tail ∝ (ln W)^(-3) has no finite
moment of any positive order, so the expected branching factor is infinite.
For the cusp-correct guide the prediction is a hard bound w <= exp(dtau * (E_T - min E_L)).
"""
import sys
import numpy as np
from scipy import integrate

print("python", sys.version.split()[0], "| numpy", np.__version__)
rng = np.random.default_rng(4_10_2026)

E_T = -0.5
alpha = 0.8
a_g = 8 / (9 * np.pi)


def unit_vectors(n):
    v = rng.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]


def u_cusp(r):
    return alpha * r + (1 - alpha) * r / (1 + r)


def du_cusp(r):
    return alpha + (1 - alpha) / (1 + r)**2


def EL_cusp(r):
    up = du_cusp(r)
    upp = -2 * (1 - alpha) / (1 + r)**3
    return -0.5 * up**2 + 0.5 * upp - (1 - alpha) * (2 + r) / (1 + r)**2


def EL_gauss(r):
    return 3 * a_g - 2 * a_g**2 * r**2 - 1 / r


def sample_R(kind, n):
    """Radius from r^2 e^{-r} (Gamma(3,1)), thinned by Psi_T for the guided cases."""
    out = np.empty(0)
    while out.size < n:
        r = rng.gamma(3.0, 1.0, size=2 * n)
        if kind == "naive":
            keep = r
        elif kind == "cusp":
            keep = r[rng.random(r.size) < np.exp(-u_cusp(r))]
        else:
            keep = r[rng.random(r.size) < np.exp(-a_g * r**2)]
        out = np.concatenate([out, keep])
    r = out[:n]
    return r[:, None] * unit_vectors(n)


def one_step_logw(kind, dtau, n):
    R = sample_R(kind, n)
    r = np.linalg.norm(R, axis=1)
    chi = rng.normal(size=(n, 3))
    if kind == "naive":
        Rp = R + np.sqrt(dtau) * chi
        rp = np.linalg.norm(Rp, axis=1)
        EL, ELp = -1 / r, -1 / rp
    elif kind == "cusp":
        F = -du_cusp(r)[:, None] * R / r[:, None]
        Rp = R + dtau * F + np.sqrt(dtau) * chi
        rp = np.linalg.norm(Rp, axis=1)
        EL, ELp = EL_cusp(r), EL_cusp(rp)
    else:
        F = -2 * a_g * R
        Rp = R + dtau * F + np.sqrt(dtau) * chi
        rp = np.linalg.norm(Rp, axis=1)
        EL, ELp = EL_gauss(r), EL_gauss(rp)
    return -dtau * (0.5 * (EL + ELp) - E_T)


# walker densities at the nucleus, normalised in 3D
rho0 = {
    "naive": 1 / (8 * np.pi),                       # e^{-r} / int e^{-r} d^3r, int = 8 pi
    "gauss": 1 / (4 * np.pi * integrate.quad(lambda r: r**2 * np.exp(-a_g * r**2 - r), 0, np.inf)[0]),
}
print(f"rho(0): naive {rho0['naive']:.6f}, gauss {rho0['gauss']:.6f}")
print(f"cusp guide: min E_L on [0,200] = {EL_cusp(np.linspace(0,200,200001)).min():.6f}, "
      f"max E_L = {EL_cusp(np.linspace(0,200,200001)).max():.6f}")

thresholds = np.arange(1, 13)
results = {}
for kind, dtau, n_total in [("naive", 0.2, 200_000_000), ("naive", 0.1, 200_000_000),
                            ("gauss", 0.2, 200_000_000), ("cusp", 0.2, 50_000_000)]:
    chunk = 5_000_000
    counts = np.zeros(thresholds.size, dtype=np.int64)
    lw_max = -np.inf
    mean_w_acc = 0.0
    for _ in range(n_total // chunk):
        lw = one_step_logw(kind, dtau, chunk)
        counts += (lw[:, None] > thresholds[None, :]).sum(axis=0)
        lw_max = max(lw_max, lw.max())
        mean_w_acc += np.exp(np.minimum(lw, 700)).sum()
    results[(kind, dtau)] = (n_total, counts, lw_max)
    print(f"\n{kind:5s} dtau={dtau}  samples={n_total:.1e}  max ln w = {lw_max:.3f}  "
          f"sample mean of w = {mean_w_acc/n_total:.6g}")
    print("   ln W   count    P_emp(w>W)      P_pred(w>W)    ratio")
    for L, c in zip(thresholds, counts):
        if kind == "cusp":
            pred = 0.0
        else:
            pred = 2 * (4 * np.pi / 3) * rho0[kind] * (dtau / (2 * L))**3
        pe = c / n_total
        ratio = pe / pred if pred > 0 else float("nan")
        print(f"   {L:4d}  {c:7d}   {pe:12.4e}   {pred:12.4e}   {ratio:6.3f}")
    if kind == "cusp":
        bound = dtau * (E_T - EL_cusp(np.linspace(0, 200, 200001)).min())
        print(f"   hard bound ln w <= {bound:.4f}; observed max {lw_max:.4f} -> respected={lw_max <= bound + 1e-12}")

np.savez("check3_branching_tail.npz",
         thresholds=thresholds,
         **{f"{k}_{d}": np.concatenate([[n], c, [m]]) for (k, d), (n, c, m) in results.items()})
print("\nsaved check3_branching_tail.npz (n, counts..., max ln w) per case")
print("done")
