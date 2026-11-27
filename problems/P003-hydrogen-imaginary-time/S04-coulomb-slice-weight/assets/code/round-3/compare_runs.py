"""
compare_runs.py -- round 2: reproducibility of the production eigenvalues.

The audit froze the numerical values of Tables 1-7 (computed in round 1 from
../../out/spectrum*.jsonl).  This round re-ran run_spectrum.py and
run_spectrum_small.py unchanged (only a docstring of slice_kernel.py changed;
the executable code is identical, checked by AST comparison) into
../out/spectrum*.jsonl.  This script compares every eigenvalue, node count and
Rayleigh quotient record by record.  Pass criterion: identical node counts and
|lambda_r2 - lambda_r1| <= 1e-15 * |lambda_r1| for every eigenvalue (bitwise
reproduction is expected on the same machine and library versions; the
tolerance allows for nondeterministic BLAS summation order).
Library versions: python 3.13.18, numpy 2.5.3, scipy 1.18.1
Run (from this directory):  python3 compare_runs.py
"""
import json
import numpy as np

def load(path):
    out = {}
    for line in open(path):
        r = json.loads(line)
        out[(r["config"], round(r["tau"], 12))] = r
    return out

nfail = 0; nrec = 0; maxrel = 0.0; nbit = 0; nval = 0
for name in ("spectrum.jsonl", "spectrum_small.jsonl"):
    r1 = load(f"../../out/{name}"); r2 = load(f"../out/{name}")
    missing = set(r1) ^ set(r2)
    print(f"{name}: round-1 records {len(r1)}, round-2 records {len(r2)}, keys in only one run: {len(missing)}")
    nfail += len(missing)
    for k in sorted(set(r1) & set(r2)):
        a, b = r1[k], r2[k]; nrec += 1
        if a["nodes"] != b["nodes"] or a["N"] != b["N"] or a["npairs"] != b["npairs"]:
            nfail += 1; print("  structural mismatch", k)
        for l in a["eig"]:
            for x, y in zip(a["eig"][l], b["eig"][l]):
                nval += 1
                rel = abs(y - x)/abs(x)
                if not np.isfinite(rel) or rel > 1e-15:
                    nfail += 1
                maxrel = max(maxrel, rel) if np.isfinite(rel) else np.inf
                nbit += (x == y)
            ra, rb = a["rayleigh"][l], b["rayleigh"][l]
            if not (np.isfinite(rb) and abs(rb - ra) <= 1e-15*abs(ra)):
                nfail += 1
print(f"records compared: {nrec}; eigenvalues compared: {nval}; bitwise identical: {nbit}; "
      f"max relative difference: {maxrel:.1e}; failures: {nfail}")
