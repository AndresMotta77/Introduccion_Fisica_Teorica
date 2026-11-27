"""
check4_guided_dmc.py

Pilot check 4: importance-sampled diffusion Monte Carlo for the hydrogen ground state,
time-step sweep, with two guiding functions.

Units: Hartree atomic units. H = -(1/2) Laplacian - 1/r.

Guides (both deliberately inexact):
  cusp   Psi_T = exp(-u), u = alpha r + (1 - alpha) r/(1 + r), alpha = 0.8.
         u'(0) = 1, so the Kato cusp is satisfied and E_L is bounded on [0, inf).
  gauss  Psi_T = exp(-a r^2), a = 8/(9 pi). No cusp; E_L = 3a - 2 a^2 r^2 - 1/r is
         unbounded below at the nucleus.

Algorithm (drift-diffusion with Metropolis accept/reject, symmetric branching; in the
spirit of Reynolds et al. 1982 and Umrigar et al. 1993 but without their drift and
branching modifications near the nucleus):
  R' = R + dtau F(R) + sqrt(dtau) chi,           F = grad ln Psi_T
  accept with min(1, Psi_T(R')^2 G(R <- R') / [Psi_T(R)^2 G(R' <- R)])
  tau_eff = dtau * <accepted squared displacement> / <proposed squared displacement>
  w = exp(-tau_eff [ (E_L(R) + E_L(R_new))/2 - E_T ]),  copies = floor(w + U)
  E_T = running mean of E_mix - ln(N / N0) / tau_c,   tau_c = 1
Estimators, averaged over walkers then over time after equilibration:
  E_mix  = <E_L>,  <r>_mix = <r>  (mixed estimators; E_mix is exact as dtau -> 0,
  <r>_mix is not the pure ground-state <r>).
Errors: blocking with 5 a.u. blocks.

Independent references, by quadrature from the definitions (no DMC data used):
  E_0 = -1/2, <r>_0 = 3/2 for Phi_0 = e^{-r}
  <r>_mix,exact = int r Psi_T Phi_0 d^3r / int Psi_T Phi_0 d^3r
  <r>_VMC       = int r Psi_T^2 d^3r / int Psi_T^2 d^3r
  E_VMC         = int E_L Psi_T^2 / int Psi_T^2
Extrapolated estimator 2 <r>_mix - <r>_VMC (error second order in Psi_T - Phi_0).
Mutant: report <r>_mix as if it were <r>_0 and test whether that is rejected.
"""
import sys
import time
import numpy as np
from scipy import integrate

print("python", sys.version.split()[0], "| numpy", np.__version__)
rng = np.random.default_rng(2026_10_04)

alpha = 0.8
a_g = 8 / (9 * np.pi)


class Cusp:
    name = "cusp"

    @staticmethod
    def u(r):
        return alpha * r + (1 - alpha) * r / (1 + r)

    @staticmethod
    def du(r):
        return alpha + (1 - alpha) / (1 + r)**2

    @staticmethod
    def EL(r):
        up = Cusp.du(r)
        upp = -2 * (1 - alpha) / (1 + r)**3
        return -0.5 * up**2 + 0.5 * upp - (1 - alpha) * (2 + r) / (1 + r)**2


class Gauss:
    name = "gauss"

    @staticmethod
    def u(r):
        return a_g * r**2

    @staticmethod
    def du(r):
        return 2 * a_g * r

    @staticmethod
    def EL(r):
        return 3 * a_g - 2 * a_g**2 * r**2 - 1 / r


def references(g):
    psi = lambda r: np.exp(-g.u(r))
    I = lambda f: integrate.quad(f, 0, np.inf, limit=400)[0]
    mix_n = I(lambda r: r**3 * psi(r) * np.exp(-r))
    mix_d = I(lambda r: r**2 * psi(r) * np.exp(-r))
    v_n = I(lambda r: r**3 * psi(r)**2)
    v_d = I(lambda r: r**2 * psi(r)**2)
    e_v = I(lambda r: r**2 * psi(r)**2 * g.EL(r)) / v_d
    return mix_n / mix_d, v_n / v_d, e_v


def sample_psi2(g, n):
    """Initial walkers from Psi_T^2 (a VMC start; uses no knowledge of Phi_0)."""
    if g is Gauss:
        return rng.normal(0.0, np.sqrt(1 / (4 * a_g)), size=(n, 3))
    out = np.empty(0)
    while out.size < n:   # r^2 e^{-2u}: propose r^2 e^{-2 alpha r}, accept e^{-2(u - alpha r)} <= 1
        r = rng.gamma(3.0, 1 / (2 * alpha), size=2 * n)
        out = np.concatenate([out, r[rng.random(r.size) < np.exp(-2 * (g.u(r) - alpha * r))]])
    v = rng.normal(size=(n, 3))
    return out[:n, None] * v / np.linalg.norm(v, axis=1)[:, None]


def run(g, dtau, N0=2000, t_eq=20.0, t_prod=400.0, tau_c=1.0, block_t=5.0):
    n_eq = int(round(t_eq / dtau))
    n_prod = int(round(t_prod / dtau))
    R = sample_psi2(g, N0)
    E_T = -0.5
    E_hist, r_hist = [], []
    acc_sum = prop_sum = 0.0
    w_max = 0.0
    N_max = N0
    E_run = -0.5
    for step in range(n_eq + n_prod):
        r = np.linalg.norm(R, axis=1)
        F = -(g.du(r) / r)[:, None] * R
        chi = rng.normal(size=R.shape)
        Rp = R + dtau * F + np.sqrt(dtau) * chi
        rp = np.linalg.norm(Rp, axis=1)
        Fp = -(g.du(rp) / rp)[:, None] * Rp
        log_ratio = (-2 * g.u(rp) + 2 * g.u(r)
                     - np.sum((R - Rp - dtau * Fp)**2, axis=1) / (2 * dtau)
                     + np.sum((Rp - R - dtau * F)**2, axis=1) / (2 * dtau))
        acc = np.log(rng.random(R.shape[0])) < np.minimum(log_ratio, 0.0)
        d2 = np.sum((Rp - R)**2, axis=1)
        acc_sum += np.sum(d2 * acc)
        prop_sum += np.sum(d2)
        tau_eff = dtau * acc_sum / prop_sum
        Rn = np.where(acc[:, None], Rp, R)
        rn = np.where(acc, rp, r)
        ELo, ELn = g.EL(r), g.EL(rn)
        logw = -tau_eff * (0.5 * (ELo + ELn) - E_T)
        w = np.exp(np.minimum(logw, 50.0))
        w_max = max(w_max, float(np.exp(logw.max())) if logw.max() < 700 else np.inf)
        copies = np.floor(w + rng.random(w.size)).astype(np.int64)
        R = np.repeat(Rn, copies, axis=0)
        ELs = np.repeat(ELn, copies)
        rs = np.repeat(rn, copies)
        N = R.shape[0]
        N_max = max(N_max, N)
        if N == 0 or N > 50 * N0:
            return dict(failed=True, step=step, N=N, w_max=w_max)
        E_now = ELs.mean()
        E_run = E_run + (E_now - E_run) * min(1.0, dtau / 5.0)
        E_T = E_run - np.log(N / N0) / tau_c
        if step >= n_eq:
            E_hist.append(E_now)
            r_hist.append(rs.mean())
    E_hist, r_hist = np.array(E_hist), np.array(r_hist)
    nb = int(round(block_t / dtau))
    nblk = E_hist.size // nb
    Eb = E_hist[:nblk * nb].reshape(nblk, nb).mean(axis=1)
    rb = r_hist[:nblk * nb].reshape(nblk, nb).mean(axis=1)
    return dict(failed=False, E=Eb.mean(), dE=Eb.std(ddof=1) / np.sqrt(nblk),
                r=rb.mean(), dr=rb.std(ddof=1) / np.sqrt(nblk),
                acc=acc_sum / prop_sum, tau_eff=tau_eff, w_max=w_max, N_max=N_max, nblk=nblk)


out = {}
for g, dts in [(Cusp, [0.32, 0.16, 0.08, 0.04, 0.02, 0.01]), (Gauss, [0.32, 0.16, 0.08, 0.04, 0.02, 0.01])]:
    rmix, rvmc, evmc = references(g)
    print(f"\nguide={g.name}: quadrature references  <r>_mix,exact={rmix:.6f}  <r>_VMC={rvmc:.6f}  "
          f"E_VMC={evmc:.6f}  (E_0=-0.5, <r>_0=1.5)")
    print("   dtau    E_mix               <r>_mix            accept  tau_eff/dtau  max w      N_max  blocks  wall")
    rows = []
    for dt in dts:
        t0 = time.time()
        res = run(g, dt)
        wall = time.time() - t0
        if res["failed"]:
            print(f"   {dt:5.3f}   FAILED at step {res['step']} with N={res['N']}, max w={res['w_max']:.3g}")
            rows.append((dt, np.nan, np.nan, np.nan, np.nan))
            continue
        print(f"   {dt:5.3f}   {res['E']:.5f} +- {res['dE']:.5f}   {res['r']:.4f} +- {res['dr']:.4f}"
              f"   {res['acc']:.4f}  {res['tau_eff']/dt:.4f}      {res['w_max']:.4g}  {res['N_max']:6d}  {res['nblk']:4d}  {wall:5.1f}s")
        rows.append((dt, res["E"], res["dE"], res["r"], res["dr"]))
    rows = np.array(rows)
    good = ~np.isnan(rows[:, 1])
    x, y, s = rows[good, 0], rows[good, 1], rows[good, 2]
    # weighted fits E = E0 + c1 dtau (+ c2 dtau^2)
    for deg in (1, 2):
        if x.size < deg + 2:
            print(f"   fit degree {deg}: skipped, only {x.size} usable time steps")
            continue
        Wt = 1 / s**2
        A = np.vander(x, deg + 1, increasing=True)
        cov = np.linalg.inv(A.T @ (A * Wt[:, None]))
        coef = cov @ (A.T @ (Wt * y))
        chi2 = np.sum(Wt * (y - A @ coef)**2)
        print(f"   fit degree {deg}: E(dtau->0) = {coef[0]:.5f} +- {np.sqrt(cov[0,0]):.5f}, "
              f"slope = {coef[1]:+.4f}, chi2/dof = {chi2/(x.size-deg-1):.2f}  -> |E0+0.5|/sigma = {abs(coef[0]+0.5)/np.sqrt(cov[0,0]):.2f}")
    # mixed <r> at the smallest dtau
    rm, drm = rows[good, 3][-1], rows[good, 4][-1]
    print(f"   <r>_mix (smallest dtau) = {rm:.4f} +- {drm:.4f}  vs quadrature mixed {rmix:.4f}: z = {(rm-rmix)/drm:+.2f}")
    print(f"   extrapolated 2<r>_mix - <r>_VMC = {2*rm - rvmc:.4f}  vs exact 1.5")
    print(f"   mutant: read <r>_mix as pure <r>_0: |{rm:.4f} - 1.5|/sigma = {abs(rm-1.5)/drm:.1f} -> rejected={abs(rm-1.5)/drm > 5}")
    out[g.name] = dict(rows=rows, rmix=rmix, rvmc=rvmc, evmc=evmc)

np.savez("check4_guided_dmc.npz",
         cusp_rows=out["cusp"]["rows"], gauss_rows=out["gauss"]["rows"],
         cusp_refs=np.array([out["cusp"]["rmix"], out["cusp"]["rvmc"], out["cusp"]["evmc"]]),
         gauss_refs=np.array([out["gauss"]["rmix"], out["gauss"]["rvmc"], out["gauss"]["evmc"]]))
print("\nsaved check4_guided_dmc.npz")
print("done")
