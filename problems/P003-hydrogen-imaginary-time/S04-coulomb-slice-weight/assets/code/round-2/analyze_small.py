"""
analyze_small.py -- merges the main study (REF, R=80, tau >= 1/32) with the
small-tau extension (XREF, R=40, tau < 1/32) for 1s, 2s, 2p, and repeats the
order analysis over tau in [1/256, 1/2] (factor 128).

Uncertainty of an XREF value: max(|XG12-XREF|, |XF128-XREF|, |XV48-XREF|) plus a
box term = max over the two overlap taus (1/16, 1/32) of |XREF - REF| (REF has
R=80).  XB30 (R=30) is printed to show box sensitivity but not used: R=30 is
too small for 2s at this precision, so |XB30-XREF| over-estimates the R=40 error.
Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 analyze_small.py
"""
import json
import numpy as np

main = [json.loads(l) for l in open("../out/spectrum.jsonl")]
small = [json.loads(l) for l in open("../out/spectrum_small.jsonl")]
M = {(r["config"], round(r["tau"], 12)): r for r in main}
S = {(r["config"], round(r["tau"], 12)): r for r in small}
STATES = [("1s", 0, 0, 1), ("2s", 0, 1, 2), ("2p", 1, 0, 2)]
Eex = {"1s": -0.5, "2s": -0.125, "2p": -0.125}

def E(rec, st):
    name, l, j, n = st
    assert rec["nodes"][str(l)][j] == n - l - 1
    return -np.log(rec["eig"][str(l)][j])/rec["tau"]

print("=== overlap: XREF (R=40, m=10) vs REF (R=80, m=14) ===")
box = {}
for st in STATES:
    d = [E(S[("XREF", round(t, 12))], st) - E(M[("REF", round(t, 12))], st) for t in (1/16, 1/32)]
    box[st[0]] = max(abs(x) for x in d)
    print(f"  {st[0]}: tau=1/16: {d[0]:+.2e}   tau=1/32: {d[1]:+.2e}")

taus_s = sorted({round(r["tau"], 12) for r in small if r["config"] == "XREF" and r["tau"] < 0.03}, reverse=True)
print("\n=== extension convergence: E(variant) - E(XREF) [hartree] ===")
U = {st[0]: [] for st in STATES}
for st in STATES:
    print(f" state {st[0]}:   tau      XG12       XF128      XV48       XB30(not used)")
    for t in taus_s:
        x = E(S[("XREF", t)], st)
        d = {v: E(S[(v, t)], st) - x for v in ("XG12", "XF128", "XV48", "XB30")}
        U[st[0]].append(max(abs(d["XG12"]), abs(d["XF128"]), abs(d["XV48"])) + box[st[0]])
        print(f"            {t:9.7f}  {d['XG12']:+.2e}  {d['XF128']:+.2e}  {d['XV48']:+.2e}  {d['XB30']:+.2e}")

# merged series
taus_m = sorted({round(r["tau"], 12) for r in main if r["config"] == "REF"}, reverse=True)
def u_main(t, st):
    x = E(M[("REF", t)], st)
    return max(abs(E(M[(v, t)], st) - x) for v in ("G12", "B70", "F128", "V48"))
T = np.array(taus_m + taus_s)
EE = {st[0]: np.array([E(M[("REF", t)], st) for t in taus_m] + [E(S[("XREF", t)], st) for t in taus_s]) for st in STATES}
UU = {st[0]: np.array([u_main(t, st) for t in taus_m] + U[st[0]]) for st in STATES}

print("\n=== merged table: E(tau), E - E_exact, uncertainty u ===")
print("   tau        " + "".join(f"{s[0]:>17s}{'E-Eex':>13s}{'u':>9s}" for s in STATES))
for i, t in enumerate(T):
    print(f" {t:10.7f} " + "".join(f"{EE[s[0]][i]:17.12f}{EE[s[0]][i]-Eex[s[0]]:13.5e}{UU[s[0]][i]:9.1e}" for s in STATES))

print("\n=== local exponents over the merged range (dE = E - E_exact; factor sqrt2 steps) ===")
q = {s[0]: EE[s[0]] - Eex[s[0]] for s in STATES}
q["2s-2p"] = EE["2s"] - EE["2p"]; UU["2s-2p"] = UU["2s"] + UU["2p"]
names = ["1s", "2s", "2p", "2s-2p"]
print("   tau(geo)   " + "".join(f"{n:>17s}" for n in names))
for i in range(len(T) - 1):
    L = np.log(T[i]/T[i + 1]); row = ""
    for n in names:
        p = np.log(q[n][i]/q[n][i + 1])/L
        dp = (UU[n][i]/abs(q[n][i]) + UU[n][i + 1]/abs(q[n][i + 1]))/L
        row += f"{p:9.4f}+-{dp:6.0e}"
    print(f"  {np.sqrt(T[i]*T[i+1]):9.7f} " + row)

print("\n=== comparison quantities over the merged range ===")
print("   tau          8^0*dE1s/t^1.5   8*dE2s/t^1.5    dE2p/t^2 / (1/576)")
for i, t in enumerate(T):
    print(f"  {t:10.7f}   {q['1s'][i]/t**1.5:12.6f}   {8*q['2s'][i]/t**1.5:12.6f}   {q['2p'][i]/t**2*576:12.6f}")

print("\n=== power-law fits dE = c tau^p on windows of 4 consecutive tau (unweighted, log-log) ===")
for n in names:
    out = []
    for i0 in range(len(T) - 3):
        sl = slice(i0, i0 + 4)
        A = np.vstack([np.ones(4), np.log(T[sl])]).T
        coef = np.linalg.lstsq(A, np.log(np.abs(q[n][sl])), rcond=None)[0]
        out.append(f"[{T[sl][0]:.3g},{T[sl][-1]:.3g}] p={coef[1]:.4f}")
    print(f" {n}: " + "; ".join(out))

print("\n=== descriptive model fits on the merged range (labelled models, not assumptions of the result) ===")
for n in ("1s", "2s"):
    y = q[n]      # round 2: unused weight array removed (audit F1.6)
    for label, cols in (("dE = a t^1.5 + b t^2 ln t + c t^2",
                         [T**1.5, T**2*np.log(T), T**2]),
                        ("dE = a t^1.5 + b t^2 + c t^2.5",
                         [T**1.5, T**2, T**2.5]),
                        ("dE = a t^1.5 ln(1/t) + b t^1.5 + c t^2",
                         [T**1.5*np.log(1/T), T**1.5, T**2])):
        for sel_name, sel in (("all 15 taus", slice(0, len(T))), ("tau <= 1/8 (11 taus)", T <= 0.125 + 1e-12)):
            A = np.vstack(cols).T[sel]; yy = y[sel]
            coef, res, *_ = np.linalg.lstsq(A, yy, rcond=None)
            r = yy - A @ coef
            print(f"  {n}: {label:42s} [{sel_name}]: coef = {', '.join(f'{c:+.5e}' for c in coef)};"
                  f" max|resid|/u = {np.max(np.abs(r)/UU[n][sel]):.1e}; max|resid|/dE = {np.max(np.abs(r/yy)):.1e}")
