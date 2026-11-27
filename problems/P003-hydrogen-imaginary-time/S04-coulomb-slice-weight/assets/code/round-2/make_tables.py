"""
make_tables.py -- prints the markdown result tables of §3.4 of the answer directly
from ../out/spectrum.jsonl and ../out/spectrum_small.jsonl (no hand transcription).
Uncertainty Upsilon (eq. (C9) of the answer): as in analyze.py / analyze_small.py.
Round 2: docstring section reference corrected (§3.4, was §5); captions and
headers put in LaTeX math (audit F1.6); numerical content unchanged.
Library versions: python 3.13.18, numpy 2.5.3
Run (from this directory):  python3 make_tables.py
"""
import json
import numpy as np

main = [json.loads(l) for l in open("../out/spectrum.jsonl")]
small = [json.loads(l) for l in open("../out/spectrum_small.jsonl")]
M = {(r["config"], round(r["tau"], 12)): r for r in main}
S = {(r["config"], round(r["tau"], 12)): r for r in small}
ST = [("1s", 0, 0, 1), ("2s", 0, 1, 2), ("3s", 0, 2, 3), ("2p", 1, 0, 2), ("3p", 1, 1, 3), ("3d", 2, 0, 3)]

def E(rec, st):
    name, l, j, n = st
    assert rec["nodes"][str(l)][j] == n - l - 1
    return -np.log(rec["eig"][str(l)][j])/rec["tau"]

taus = sorted({round(r["tau"], 12) for r in main if r["config"] == "REF"}, reverse=True)
def u(t, st):
    x = E(M[("REF", t)], st)
    return max(abs(E(M[(v, t)], st) - x) for v in ("G12", "B70", "F128", "V48"))

print("Table 1. $E_{nl}(\\tau)$ in hartree (REF: $R = 80$, $n_{\\mathrm{pan}} = 14$, $n_\\varphi = 192$, $n_v = 64$); "
      "$\\Upsilon$ is the largest numerical uncertainty (C9) over the six states.\n")
print("| $\\tau$ | " + " | ".join(s[0] for s in ST) + " | $\\Upsilon$ |")
print("|---|" + "---|"*7)
for t in taus:
    print(f"| {t:.6f} | " + " | ".join(f"{E(M[('REF', t)], s):.12f}" for s in ST) +
          f" | {max(u(t, s) for s in ST):.0e} |")
print("| exact | " + " | ".join(f"{-1/(2*s[3]**2):.12f}" for s in ST) + " | |")

print("\nTable 2. $E_{nl}(\\tau) - E_n$ in hartree.\n")
print("| $\\tau$ | " + " | ".join(s[0] for s in ST) + " |")
print("|---|" + "---|"*6)
for t in taus:
    print(f"| {t:.6f} | " + " | ".join(f"{E(M[('REF', t)], s) + 1/(2*s[3]**2):.6e}" for s in ST) + " |")

print("\nTable 3. Splittings in hartree (exact value $0$).\n")
print("| $\\tau$ | $E_{2s} - E_{2p}$ | $E_{3s} - E_{3p}$ | $E_{3p} - E_{3d}$ |")
print("|---|---|---|---|")
for t in taus:
    e = {s[0]: E(M[("REF", t)], s) for s in ST}
    print(f"| {t:.6f} | {e['2s']-e['2p']:.6e} | {e['3s']-e['3p']:.6e} | {e['3p']-e['3d']:.6e} |")

print("\nTable 4. Extension (XREF: $R = 40$, $n_{\\mathrm{pan}} = 10$, $n_\\varphi = 192$, $n_v = 64$), 1s, 2s, 2p only.\n")
box = {s[0]: max(abs(E(S[("XREF", round(x, 12))], s) - E(M[("REF", round(x, 12))], s)) for x in (1/16, 1/32))
       for s in ST if s[0] in ("1s", "2s", "2p")}
ts = sorted({round(r["tau"], 12) for r in small if r["config"] == "XREF" and r["tau"] < 0.03}, reverse=True)
print("| $\\tau$ | $E_{1s}$ | $E_{1s} - E_1$ | $E_{2s}$ | $E_{2s} - E_2$ | $E_{2p}$ | $E_{2p} - E_2$ | $\\Upsilon$ |")
print("|---|---|---|---|---|---|---|---|")
for t in ts:
    cells = []; uu = 0
    for s in ST:
        if s[0] not in ("1s", "2s", "2p"):
            continue
        x = E(S[("XREF", t)], s)
        uu = max(uu, max(abs(E(S[(v, t)], s) - x) for v in ("XG12", "XF128", "XV48")) + box[s[0]])
        cells += [f"{x:.12f}", f"{x + 1/(2*s[3]**2):.6e}"]
    print(f"| {t:.7f} | " + " | ".join(cells) + f" | {uu:.0e} |")

# ---------------------------------------------------------------- Table 5
VAR = ["G10", "G12", "B60", "B70", "F128", "V48"]
print("\nTable 5. Convergence: maximum over the nine values of $\\tau$ of $\\vert E^{\\mathrm{variant}} - E^{\\mathrm{REF}}\\vert$ in hartree.\n")
print("| state | " + " | ".join(VAR) + " |")
print("|---|" + "---|"*6)
for s in ST:
    row = []
    for v in VAR:
        row.append(f"{max(abs(E(M[(v, t)], s) - E(M[('REF', t)], s)) for t in taus):.1e}")
    print(f"| {s[0]} | " + " | ".join(row) + " |")
print("\n| state (extension) | XG12 | XF128 | XV48 | XB30 (not used) | XREF $-$ REF at $\\tau = 1/16, 1/32$ |")
print("|---|---|---|---|---|---|")
for s in ST:
    if s[0] not in ("1s", "2s", "2p"):
        continue
    row = [f"{max(abs(E(S[(v, t)], s) - E(S[('XREF', t)], s)) for t in ts):.1e}" for v in ("XG12", "XF128", "XV48", "XB30")]
    ov = [E(S[("XREF", round(x, 12))], s) - E(M[("REF", round(x, 12))], s) for x in (1/16, 1/32)]
    print(f"| {s[0]} | " + " | ".join(row) + f" | {ov[0]:.1e}, {ov[1]:.1e} |")

# ---------------------------------------------------------------- Table 6
def full_series(s):
    t = list(taus); e = [E(M[("REF", x)], s) for x in taus]
    if s[0] in ("1s", "2s", "2p"):
        t += ts; e += [E(S[("XREF", x)], s) for x in ts]
    return np.array(t), np.array(e)
print("\nTable 6. Local exponents $p_k = \\ln(\\Delta E_k/\\Delta E_{k+1})/\\ln\\sqrt2$, with $\\Delta E = E_{nl}(\\tau) - E_n$, "
      "at the geometric-mean $\\tau$ of each pair.\n")
names = [s[0] for s in ST] + ["2s-2p", "3s-3p", "3p-3d"]
ser = {}
for s in ST:
    t, e = full_series(s); ser[s[0]] = (t, e + 1/(2*s[3]**2))
for k in ("2s-2p", "3s-3p", "3p-3d"):
    a, b = k.split("-"); ta, ea = full_series(next(x for x in ST if x[0] == a)); tb, eb = full_series(next(x for x in ST if x[0] == b))
    n = min(len(ta), len(tb)); ser[k] = (ta[:n], ea[:n] - eb[:n])
tall = ser["1s"][0]
print("| $\\tau$ | " + " | ".join(names) + " |")
print("|---|" + "---|"*len(names))
for i in range(len(tall) - 1):
    cells = []
    for k in names:
        t, d = ser[k]
        cells.append(f"{np.log(d[i]/d[i+1])/np.log(np.sqrt(2)):.4f}" if i + 1 < len(t) else "")
    print(f"| {np.sqrt(tall[i]*tall[i+1]):.5f} | " + " | ".join(cells) + " |")

# ---------------------------------------------------------------- Table 7
def aitken(a0, a1, a2):
    d1 = a1 - a0; d2 = a2 - a1
    return a2 - d2*d2/(d2 - d1)
print("\nTable 7. Extrapolation to $\\tau \\to 0$ by Aitken $\\Delta^2$ on the last three values of $E(\\tau)$ (exact value not used); "
      "drift is the difference from the estimate one step earlier, taken as the extrapolation uncertainty.\n")
print("| state | $\\tau_{\\min}$ | $E(\\tau_{\\min})$ | $E_0$ (Aitken) | drift | $E_0 - E_n$ | $E(\\tau_{\\min}) - E_n$ |")
print("|---|---|---|---|---|---|---|")
for s in ST:
    t, e = full_series(s)
    k = len(t) - 1
    E0 = aitken(e[k-2], e[k-1], e[k]); E0p = aitken(e[k-3], e[k-2], e[k-1])
    En = -1/(2*s[3]**2)
    print(f"| {s[0]} | {t[k]:.7f} | {e[k]:.12f} | {E0:.12f} | {abs(E0-E0p):.1e} | {E0-En:+.2e} | {e[k]-En:+.2e} |")
