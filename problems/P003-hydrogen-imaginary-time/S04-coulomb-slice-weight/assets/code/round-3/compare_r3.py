"""
compare_r3.py -- round 3: reproducibility of the code and of every logged output.

Round 3 is a presentation-only cleanup (audit 2, finding F2.1).  No script was
edited.  This check establishes that, so that the round-3 logs pasted in
answer-3.md section 4 can be read as a re-run of the same computation.

Claims under test:
 (1) Every file in ../../r2/code is byte-identical (SHA-256) to the file of the
     same name in ../code.  New round-3 files are listed separately.
 (2) Every output file in ../../r2/out has a round-3 counterpart in ../out
     with identical content.  The only normalisation is the removal of
     wall-clock timings: the 't=  12.3s' fields of the two production logs,
     and the last column, t[s], of the B2 table in check_b.out, which is the
     wall-clock time of the direct quadrature (time.time() in check_b.py).
     Any other differing line is printed verbatim and counts as a failure.
     Run 1 of this script removed only the production-log timings and failed
     on the B2 t[s] column; run 2 adds that column (answer-3.md section 4.10).
 (3) Every record of ../out/spectrum*.jsonl equals the round-2 record and the
     round-1 record (../../out) field by field, except the timing fields
     t_build and t_total.  Eigenvalues and Rayleigh quotients are compared as
     floats with ==, i.e. bitwise.

Would catch: an edit to any script between rounds 2 and 3; nondeterminism of
  any script; a missing, truncated or corrupted log or data file; a change in
  the regenerated code diffs against round 1.
Would not catch: anything about correctness (an error present identically in
  both rounds passes); a difference confined to the removed timing fields.
Run (from this directory):  python3 compare_r3.py
"""
import hashlib
import json
import os
import re

R1, R2, R3 = "../..", "../../r2", ".."

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

nfail = 0

# (1) code identity
print("=== (1) code: round 3 against round 2 (SHA-256) ===")
c2 = sorted(f for f in os.listdir(f"{R2}/code") if f.endswith(".py"))
c3 = sorted(f for f in os.listdir(f"{R3}/code") if f.endswith(".py"))
same = 0
for f in c2:
    if f not in c3:
        nfail += 1; print(f"  MISSING in round 3: {f}")
    elif sha(f"{R2}/code/{f}") != sha(f"{R3}/code/{f}"):
        nfail += 1; print(f"  DIFFERS: {f}")
    else:
        same += 1
print(f"  round-2 scripts: {len(c2)}; byte-identical in round 3: {same}")
print(f"  new in round 3: {sorted(set(c3) - set(c2))}")

# (2) outputs
print("=== (2) outputs: round 3 against round 2 ===")
TIMING = re.compile(r"t=\s*[0-9.]+s")
def norm(text, name):
    if name.startswith("run_spectrum"):
        return TIMING.sub("t=<removed>", text)
    if name == "check_b.out":
        out, in_b2 = [], False
        for line in text.split("\n"):
            if line.startswith("=== B2"):
                in_b2 = True
            elif line.startswith("B2 failures"):
                in_b2 = False
            elif in_b2 and not line.lstrip().startswith("case"):
                line = re.sub(r"\s+[0-9.]+$", "  t=<removed>", line)
            out.append(line)
        return "\n".join(out)
    return text
o2 = sorted(f for f in os.listdir(f"{R2}/out") if not f.endswith(".jsonl"))
o3 = sorted(f for f in os.listdir(f"{R3}/out") if not f.endswith(".jsonl"))
for f in o2:
    if f not in o3:
        nfail += 1; print(f"  {f:28s} MISSING in round 3"); continue
    a = norm(open(f"{R2}/out/{f}").read(), f)
    b = norm(open(f"{R3}/out/{f}").read(), f)
    raw_same = open(f"{R2}/out/{f}", "rb").read() == open(f"{R3}/out/{f}", "rb").read()
    if a == b:
        note = "identical" if raw_same else "identical after removing timings"
        print(f"  {f:28s} {note} ({len(b.splitlines())} lines)")
    else:
        nfail += 1
        la, lb = a.splitlines(), b.splitlines()
        print(f"  {f:28s} DIFFERS ({len(la)} vs {len(lb)} lines)")
        for i, (x, y) in enumerate(zip(la, lb)):
            if x != y:
                print(f"     line {i+1}: r2 {x!r}\n              r3 {y!r}")
print(f"  files only in round 3: {sorted(set(o3) - set(o2))}")

# (3) spectrum records
print("=== (3) spectrum records: round 3 against round 2 and round 1 ===")
SKIP = {"t_build", "t_total"}
def load(path):
    return [json.loads(line) for line in open(path)]
for name in ("spectrum.jsonl", "spectrum_small.jsonl"):
    r3 = load(f"{R3}/out/{name}")
    for label, base in (("round 2", R2), ("round 1", R1)):
        ref = load(f"{base}/out/{name}")
        nval = 0; bad = 0
        if len(ref) != len(r3):
            bad += 1; print(f"  {name} vs {label}: record counts {len(r3)} vs {len(ref)}")
        for a, b in zip(r3, ref):
            ka, kb = set(a) - SKIP, set(b) - SKIP
            if ka != kb or any(a[k] != b[k] for k in ka):
                bad += 1
            nval += sum(len(v) for v in a["eig"].values())
        nfail += bad
        print(f"  {name} vs {label}: {len(r3)} records, {nval} eigenvalues, "
              f"records differing in any non-timing field: {bad}")

print(f"=== failures: {nfail} ===")
