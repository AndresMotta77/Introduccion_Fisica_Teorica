"""Compare every printed Table I entry of Kole and De Raedt (arXiv:physics/0102015v1, as
transcribed in paper/kole-deraedt-2001/pi-checks/pc1_table1.py) with S03's values
(S03-oscillator-closed-form/final/final.md, table in section 3.2). Run on 2026-11-13 for the
S01-S03 deck; its output is table1_compare.out. Agree: equal after rounding S03 to 5 decimals.
Last digit: off by at most 2 in the fifth decimal. Differs: anything larger."""
pub = {(1, 1): (1.00000, 1.08198, 1.16668), (1, 10): (1.08101, 1.08198, 1.08292),
       (1, 50): (1.08194, 1.08198, 1.08202), (1, 100): (1.08197, 1.08198, 1.08199),
       (1, 500): (1.08198, 1.08198, 1.08198),
       (5, 1): (0.20000, 0.50678, 1.03333), (5, 10): (0.49199, 0.50678, 0.51938),
       (5, 50): (0.50617, 0.50678, 0.50694), (5, 100): (0.50678, 0.50678, 0.50679),
       (5, 500): (0.50678, 0.50678, 0.50679),
       (10, 1): (0.10000, 0.50005, 1.76667), (10, 10): (0.44273, 0.50005, 0.54316),
       (10, 50): (0.49757, 0.50005, 0.50234), (10, 100): (0.49942, 0.50005, 0.50064),
       (10, 500): (0.50002, 0.50005, 0.50007)}
rows = """1 1 1.1666666667 1.0000000000 1.0819767069
1 10 1.0829195400 1.0810096440 1.0819767069
1 50 1.0820152418 1.0819379555 1.0819767069
1 100 1.0819863678 1.0819670185 1.0819767069
1 500 1.0819770942 1.0819763193 1.0819767069
5 1 1.0333333333 0.2000000000 0.5067836549
5 10 0.5194026977 0.4919968670 0.5067836549
5 50 0.5073762527 0.5061655704 0.5067836549
5 100 0.5069350671 0.5066289152 0.5067836549
5 500 0.5067898198 0.5067774625 0.5067836549
10 1 1.7666666667 0.1000000000 0.5000454020
10 10 0.5431607460 0.4472727273 0.5000454020
10 50 0.5023400295 0.4975645276 0.5000454020
10 100 0.5006436192 0.4994217039 0.5000454020
10 500 0.5000701763 0.5000204092 0.5000454020"""
s03 = {}
for line in rows.splitlines():
    b, m, eh, em, ex = line.split(); s03[(int(b), int(m))] = (float(eh), float(em), float(ex))
cnt = {"agree": 0, "last digit": 0, "differs": 0}
for k in pub:
    Em_p, E_p, Eh_p = pub[k]; Eh, Em, Ex = s03[k]
    for name, p, c in (("E_m", Em_p, Em), ("Ehat", Eh_p, Eh)):
        d = abs(round(c, 5) - p)
        tag = "agree" if d < 5e-7 else ("last digit" if d <= 2.01e-5 else "differs")
        cnt[tag] += 1
        if tag != "agree":
            print(f"beta={k[0]:>2} m={k[1]:>3} {name:5s} printed {p:.5f}  S03 {c:.7f}  -> {tag}")
    if abs(round(Ex, 5) - E_p) > 5e-7:
        print(f"beta={k[0]} exact printed {E_p} vs {Ex:.7f}")
print(cnt)
