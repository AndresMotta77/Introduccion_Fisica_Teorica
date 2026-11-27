"""
analyze.py -- part (c) analysis of ../out/spectrum.jsonl (written by run_spectrum.py
and run_spectrum_small.py).  Prints:
  T1  E_nl(tau) from the REF configuration, and E_nl(tau) - E_n (exact).
  T2  convergence: E(variant) - E(REF) for every state, tau and variant.
  T3  numerical uncertainty u = max |variant - REF| over the nearest variants.
  T4  splittings E_2s-E_2p, E_3s-E_3p, E_3p-E_3d.
  T5  local exponents p = dln(dE)/dln(tau) between neighbouring tau (with error bars
      from u), both from dE = E - E_exact and exact-free from triples.
  T6  power-law fits dE = c tau^p on sliding windows; 3-parameter fits
      E(tau) = E0 + c tau^p (no exact value used) -> extrapolation.
  T7  comparison quantities: n^3 dE_ns (s states), dE/tau^2 vs <r^-4>/24 (l>=1).
  T8  inequality checks: E_1s(tau) >= -1/2 ; Rayleigh bound E_R >= E_top(l).
Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 analyze.py
"""
import json
import numpy as np
from scipy.optimize import least_squares

recs = [json.loads(l) for l in open("../out/spectrum.jsonl")]
by = {}
for r in recs:
    by[(r["config"], round(r["tau"], 12))] = r
taus = sorted({round(r["tau"], 12) for r in recs if r["config"] == "REF"}, reverse=True)
STATES = [("1s", 0, 0, 1), ("2s", 0, 1, 2), ("3s", 0, 2, 3), ("2p", 1, 0, 2), ("3p", 1, 1, 3), ("3d", 2, 0, 3)]
VARIANTS = ["G10", "G12", "B60", "B70", "F128", "V48"]
NEAREST = ["G12", "B70", "F128", "V48"]
RM4 = {"2p": 1/24, "3p": 10/729, "3d": 2/3645}          # from hydrogen_exact.py


def E_of(cfg, tau, st):
    r = by.get((cfg, tau))
    if r is None:
        return np.nan
    name, l, j, n = st
    lam = r["eig"][str(l)][j]
    assert r["nodes"][str(l)][j] == n - l - 1, (cfg, tau, name, r["nodes"][str(l)])
    # run 1 divided by the 12-decimal dictionary key `tau` instead of the exact r["tau"]
    # (relative error up to ~4e-12 in E for irrational tau); fixed here.
    return -np.log(lam)/r["tau"]


Eex = {st[0]: -1/(2*st[3]**2) for st in STATES}
E = {st[0]: np.array([E_of("REF", t, st) for t in taus]) for st in STATES}
U = {}
print("node-count identification asserted for every record used (n - l - 1 nodes).")
print("tau values (REF):", ", ".join(f"{t:.6g}" for t in taus))

print("\n=== T1: E_nl(tau) [hartree], REF configuration ===")
print("   tau     " + "".join(f"{s[0]:>19s}" for s in STATES))
for i, t in enumerate(taus):
    print(f" {t:9.6f} " + "".join(f"{E[s[0]][i]:19.12f}" for s in STATES))
print("\n    E_nl(tau) - E_n  [hartree]")
print("   tau     " + "".join(f"{s[0]:>14s}" for s in STATES))
for i, t in enumerate(taus):
    print(f" {t:9.6f} " + "".join(f"{E[s[0]][i]-Eex[s[0]]:14.6e}" for s in STATES))

print("\n=== T2: convergence, E(variant) - E(REF) [hartree] ===")
for st in STATES:
    print(f" state {st[0]}:")
    print("   tau     " + "".join(f"{v:>11s}" for v in VARIANTS))
    u = []
    for i, t in enumerate(taus):
        d = {v: E_of(v, t, st) - E[st[0]][i] for v in VARIANTS}
        u.append(np.nanmax([abs(d[v]) for v in NEAREST]))
        print(f" {t:9.6f} " + "".join(f"{d[v]:11.2e}" for v in VARIANTS))
    U[st[0]] = np.array(u)

print("\n=== T3: numerical uncertainty u(tau) = max|G12,B70,F128,V48 - REF| [hartree] ===")
print("   tau     " + "".join(f"{s[0]:>11s}" for s in STATES))
for i, t in enumerate(taus):
    print(f" {t:9.6f} " + "".join(f"{U[s[0]][i]:11.1e}" for s in STATES))

print("\n=== T4: splittings [hartree] (exact value 0) ===")
spl = {"2s-2p": ("2s", "2p"), "3s-3p": ("3s", "3p"), "3p-3d": ("3p", "3d")}
S = {}
for k, (a, b) in spl.items():
    S[k] = E[a] - E[b]
    U["S" + k] = U[a] + U[b]
print("   tau     " + "".join(f"{k:>14s}{'u':>9s}" for k in spl))
for i, t in enumerate(taus):
    print(f" {t:9.6f} " + "".join(f"{S[k][i]:14.6e}{U['S'+k][i]:9.1e}" for k in spl))


def local_exponents(t, y, u):
    p = []; dp = []
    for i in range(len(t) - 1):
        L = np.log(t[i]/t[i + 1])
        p.append(np.log(y[i]/y[i + 1])/L)
        dp.append((u[i]/abs(y[i]) + u[i + 1]/abs(y[i + 1]))/L)
    return np.array(p), np.array(dp)


print("\n=== T5a: local exponents p_k = ln(dE_k/dE_k+1)/ln(tau_k/tau_k+1), dE = E - E_exact ===")
tt = np.array(taus)
quant = [(s[0], E[s[0]] - Eex[s[0]], U[s[0]]) for s in STATES] + \
        [(k, S[k], U["S" + k]) for k in spl]
print("  tau-pair (geo-mean) " + "".join(f"{q[0]:>15s}" for q in quant))
P = {}
for q in quant:
    P[q[0]] = local_exponents(tt, q[1], q[2])
for i in range(len(tt) - 1):
    print(f"  {np.sqrt(tt[i]*tt[i+1]):9.6f}          " +
          "".join(f"{P[q[0]][0][i]:8.4f}+-{P[q[0]][1][i]:5.0e}" if P[q[0]][1][i] < 10 else f"{'n/a':>15s}"
                  for q in quant))

print("\n=== T5b: exact-free local exponents from triples: (E_k - E_k+1)/(E_k+1 - E_k+2) = (tau_k/tau_k+1)^p ===")
print("  middle tau " + "".join(f"{s[0]:>15s}" for s in STATES))
for i in range(len(tt) - 2):
    row = []
    for s in STATES:
        e = E[s[0]]; u = U[s[0]]
        d1 = e[i] - e[i + 1]; d2 = e[i + 1] - e[i + 2]
        L = np.log(tt[i]/tt[i + 1])          # equal log spacing assumed and checked below
        assert abs(np.log(tt[i + 1]/tt[i + 2]) - L) < 1e-9
        p = np.log(d1/d2)/L if d1/d2 > 0 else np.nan
        dp = ((u[i] + u[i + 1])/abs(d1) + (u[i + 1] + u[i + 2])/abs(d2))/L
        row.append(f"{p:8.4f}+-{dp:5.0e}" if dp < 10 else f"{'n/a':>15s}")
    print(f"  {tt[i+1]:9.6f} " + "".join(row))

print("\n=== T6a: power-law fits dE = c tau^p on windows of 4 consecutive tau (weighted by u) ===")
for q in quant:
    name, y, u = q
    out = []
    for i0 in range(0, len(tt) - 3):
        sl = slice(i0, i0 + 4)
        x = np.log(tt[sl]); z = np.log(np.abs(y[sl])); w = 1/np.maximum(u[sl]/np.abs(y[sl]), 1e-6)
        A = np.vstack([np.ones_like(x), x]).T*w[:, None]
        coef, *_ = np.linalg.lstsq(A, z*w, rcond=None)
        out.append(f"[{tt[sl][0]:.4g},{tt[sl][-1]:.4g}]: p={coef[1]:.4f}, c={np.exp(coef[0])*np.sign(y[0]):.4e}")
    print(f" {name}: " + "; ".join(out))

print("\n=== T6b: 3-parameter fits E(tau) = E0 + c tau^p (exact value NOT used) on the smallest taus ===")
for s in STATES:
    name = s[0]
    for nfit in (5, 6, len(tt)):
        sl = slice(len(tt) - nfit, len(tt))
        t_ = tt[sl]; e_ = E[name][sl]; u_ = np.maximum(U[name][sl], 1e-14)
        def res(prm):
            E0, c, p = prm
            return (E0 + c*t_**p - e_)/u_
        p0 = [e_[-1] - (e_[-2] - e_[-1]), (e_[0] - e_[-1])/t_[0], 1.5]
        sol = least_squares(res, p0, x_scale=[1e-3, 1e-2, 0.1], max_nfev=20000)
        J = sol.jac; cov = np.linalg.pinv(J.T @ J)*max(1.0, np.sum(sol.fun**2)/max(1, nfit - 3))
        err = np.sqrt(np.diag(cov))
        E0, c, p = sol.x
        print(f" {name} (n_fit={nfit}, tau in [{t_[-1]:.4g},{t_[0]:.4g}]): E0={E0:.10f}+-{err[0]:.1e} "
              f"(exact {Eex[name]:.10f}, E0-exact={E0-Eex[name]:+.2e}), p={p:.4f}+-{err[2]:.1e}, c={c:.4e}, "
              f"chi2/dof={np.sum(sol.fun**2)/max(1,nfit-3):.2e}")

print("\n=== T7: comparison quantities ===")
print("  s states: n^3 (E_ns - E_n)/tau^1.5   (a common limit would indicate a |psi_ns(0)|^2 ~ 1/n^3 dominated error)")
for i, t in enumerate(taus):
    print(f"   tau={t:9.6f}: " + "  ".join(f"{s[0]}: {s[3]**3*(E[s[0]][i]-Eex[s[0]])/t**1.5:9.6f}" for s in STATES[:3]))
print("  l>=1: (E_nl - E_n)/tau^2  vs  <r^-4>_nl/24 :  " +
      ", ".join(f"{k}: {v/24:.6e}" for k, v in RM4.items()))
for i, t in enumerate(taus):
    print(f"   tau={t:9.6f}: " + "  ".join(f"{s[0]}: {(E[s[0]][i]-Eex[s[0]])/t**2:12.6e} (ratio {(E[s[0]][i]-Eex[s[0]])/t**2/(RM4[s[0]]/24):7.4f})"
                                        for s in STATES[3:]))

print("\n=== T8: inequality checks ===")
viol = 0; tot = 0
for r in recs:
    t = r["tau"]
    e1s = -np.log(r["eig"]["0"][0])/t
    tot += 1
    if (not np.isfinite(e1s)) or e1s < -0.5:      # round 2: NaN counts as violation
        viol += 1
        print(f"  VIOLATION E_1s >= -1/2: {r['config']} tau={t}: E_1s = {e1s:.12f}")
print(f"  E_1s(tau) >= -1/2 over {tot} runs (all configs): violations = {viol}; "
      f"min over runs of E_1s + 1/2 = {min(-np.log(r['eig']['0'][0])/r['tau'] + 0.5 for r in recs):.3e}")
viol = 0
for r in recs:
    for l in ("0", "1", "2"):
        Etop = -np.log(r["eig"][l][0])/r["tau"]
        ER = -np.log(r["rayleigh"][l])/r["tau"]
        if (not np.isfinite(ER)) or (not np.isfinite(Etop)) or ER < Etop - 1e-13:   # round 2: NaN guard
            viol += 1
print(f"  Rayleigh bound E_R(exact 1s/2p/3d) >= E_top(l) over {3*len(recs)} cases: violations = {viol}")
for i, t in enumerate(taus):
    r = by[("REF", t)]
    print(f"   tau={t:9.6f}: " + "  ".join(
        f"l={l}: E_R - E_top = {-np.log(r['rayleigh'][str(l)])/t - (-np.log(r['eig'][str(l)][0])/t):.2e}" for l in (0, 1, 2)))
