"""
analyze_extrap.py -- exact-free extrapolations for part (c).

Data: REF (main, tau = 2^{-1}...2^{-5} in sqrt2 steps) for all six states; for
1s, 2s, 2p additionally XREF (tau down to 2^{-8}).  Log-equally spaced taus,
ratio sqrt2.

(1) Aitken Delta^2 on E(tau_k):  E0_k = E_k - (E_k - E_{k-1})^2 / ((E_k - E_{k-1}) - (E_{k-1} - E_{k-2})).
    Exact for E = E0 + c tau^p with constant p; with a drifting effective p it is biased,
    and the bias shows up as drift of E0_k with k.  The exact E_n is used only
    AFTER the fact, to report E0_k - E_n.
(2) Aitken Delta^2 on the local-exponent sequence p_k (from dE = E - E_exact):
    p_inf_k = p_k - (p_k - p_{k-1})^2/((p_k - p_{k-1}) - (p_{k-1} - p_{k-2})).
    This assumes the increments of p_k decay geometrically; the printed increment
    ratios r_k = (p_k - p_{k-1})/(p_{k-1} - p_{k-2}) show whether they do.
(3) The same Aitken procedure on exact-free exponents from triples of E.
Uncertainties: each E carries u (from analyze*.py logic); every printed quantity is
recomputed under the 2^3 or 2^5 sign combinations of +-u on its inputs and the max
deviation is reported as 'spread' (a worst-case propagation).
Library versions: python 3.13.18, numpy 2.5.3
Run (from this directory):  python3 analyze_extrap.py
"""
import json, itertools
import numpy as np

main = [json.loads(l) for l in open("../out/spectrum.jsonl")]
small = [json.loads(l) for l in open("../out/spectrum_small.jsonl")]
M = {(r["config"], round(r["tau"], 12)): r for r in main}
S = {(r["config"], round(r["tau"], 12)): r for r in small}
ST = {"1s": (0, 0, 1), "2s": (0, 1, 2), "3s": (0, 2, 3), "2p": (1, 0, 2), "3p": (1, 1, 3), "3d": (2, 0, 3)}

def E(rec, name):
    l, j, n = ST[name]
    assert rec["nodes"][str(l)][j] == n - l - 1
    return -np.log(rec["eig"][str(l)][j])/rec["tau"]

taus_m = sorted({round(r["tau"], 12) for r in main if r["config"] == "REF"}, reverse=True)
taus_s = sorted({round(r["tau"], 12) for r in small if r["config"] == "XREF" and r["tau"] < 0.03}, reverse=True)

def series(name):
    t = list(taus_m); e = [E(M[("REF", x)], name) for x in taus_m]
    u = [max(abs(E(M[(v, x)], name) - E(M[("REF", x)], name)) for v in ("G12", "B70", "F128", "V48")) for x in taus_m]
    if name in ("1s", "2s", "2p"):
        box = max(abs(E(S[("XREF", round(x, 12))], name) - E(M[("REF", round(x, 12))], name)) for x in (1/16, 1/32))
        for x in taus_s:
            t.append(x); e.append(E(S[("XREF", x)], name))
            u.append(max(abs(E(S[(v, x)], name) - E(S[("XREF", x)], name)) for v in ("XG12", "XF128", "XV48")) + box)
    return np.array(t), np.array(e), np.array(u)

def aitken(a0, a1, a2):
    d1 = a1 - a0; d2 = a2 - a1
    return a2 - d2*d2/(d2 - d1)

def spread(f, vals, us):
    base = f(*vals); dev = 0.0
    for signs in itertools.product((-1, 1), repeat=len(vals)):
        dev = max(dev, abs(f(*[v + s*w for v, s, w in zip(vals, signs, us)]) - base))
    return base, dev

Eex = {k: -1/(2*v[2]**2) for k, v in ST.items()}
L = np.log(np.sqrt(2))

print("=== (1) Aitken extrapolation of E(tau) to tau -> 0 (exact value not used in the estimate) ===")
for name in ST:
    t, e, u = series(name)
    print(f" {name}:")
    for k in range(max(2, len(t) - 5), len(t)):
        E0, sp = spread(aitken, [e[k - 2], e[k - 1], e[k]], [u[k - 2], u[k - 1], u[k]])
        print(f"    triple ending tau={t[k]:.7f}: E0 = {E0:.12f} +- {sp:.1e}   E0 - E_n = {E0 - Eex[name]:+.3e}"
              f"   (raw E(tau) - E_n = {e[k] - Eex[name]:+.3e})")

def pk(dE0, dE1):
    return np.log(dE0/dE1)/L

print("\n=== (2) local exponents p_k (from E - E_exact), increment ratios, Aitken limits ===")
for name in list(ST) + ["2s-2p", "3s-3p", "3p-3d"]:
    if "-" in name:
        a, b = name.split("-")
        ta, ea, ua = series(a); tb, eb, ub = series(b)
        n = min(len(ta), len(tb)); t = ta[:n]; dE = ea[:n] - eb[:n]; u = ua[:n] + ub[:n]
    else:
        t, e, u = series(name); dE = e - Eex[name]
    p = np.array([pk(dE[i], dE[i + 1]) for i in range(len(t) - 1)])
    tm = np.sqrt(t[:-1]*t[1:])
    print(f" {name}: last p_k = {p[-1]:.4f} at tau~{tm[-1]:.5f}")
    for k in range(max(2, len(p) - 5), len(p)):
        r = (p[k] - p[k - 1])/(p[k - 1] - p[k - 2])
        f = lambda a, b, c, d: aitken(pk(a, b), pk(b, c), pk(c, d))
        pinf, sp = spread(f, [dE[k - 2], dE[k - 1], dE[k], dE[k + 1]], [u[k - 2], u[k - 1], u[k], u[k + 1]])
        print(f"    p_k at tau~{tm[k]:.5f}: {p[k]:.4f}; increment ratio r = {r:.3f}; Aitken p_inf = {pinf:.4f} +- {sp:.1e}")

print("\n=== (3) exact-free exponents from triples, and their Aitken limits ===")
for name in ST:
    t, e, u = series(name)
    q = lambda a, b, c: np.log((a - b)/(b - c))/L
    pf = np.array([q(e[i], e[i + 1], e[i + 2]) for i in range(len(t) - 2)])
    print(f" {name}: last exact-free p = {pf[-1]:.4f} (middle tau {t[-2]:.5f})")
    for k in range(max(2, len(pf) - 4), len(pf)):
        f = lambda a, b, c, d, g: aitken(q(a, b, c), q(b, c, d), q(c, d, g))
        pinf, sp = spread(f, list(e[k - 2:k + 3]), list(u[k - 2:k + 3]))
        print(f"    Aitken limit of exact-free p ending at middle tau {t[k+1]:.5f}: {pinf:.4f} +- {sp:.1e}")

print("\n=== (4) coefficient sequences and their Aitken limits ===")
for name, pw, ref in (("1s", 1.5, None), ("2s", 1.5, None), ("3s", 1.5, None),
                      ("2p", 2.0, 1/24/24), ("3p", 2.0, (10/729)/24), ("3d", 2.0, (2/3645)/24)):
    t, e, u = series(name); n3 = ST[name][2]**3
    c = (e - Eex[name])/t**pw
    k = len(c) - 1
    lim = aitken(c[k - 2], c[k - 1], c[k])
    extra = f"; <r^-4>/24 = {ref:.6e}; Aitken/ref = {lim/ref:.4f}" if ref else f"; n^3*limit = {n3*lim:.4f}"
    print(f" {name}: (E-E_n)/tau^{pw} last three = {c[k-2]:.6e}, {c[k-1]:.6e}, {c[k]:.6e}; Aitken limit = {lim:.6e}{extra}")
    drift = [aitken(c[j - 2], c[j - 1], c[j]) for j in range(k - 3, k + 1)]
    norm = ref if ref else 1.0/n3
    print(f"      drift of Aitken limits over the last four triples (in units of {'<r^-4>/24' if ref else '1/n^3'}): "
          + ", ".join(f"{d/norm:.4f}" for d in drift))
