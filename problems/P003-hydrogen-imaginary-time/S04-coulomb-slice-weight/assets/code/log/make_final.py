# make_final.py -- derive final/final.md, sources/independence.md (declaration and
# convergence-check parts) and audits/response-to-audit-{1,2}.md from answers/answer-3.md.
# The final document is answer-3 with sections moved out, not a rewrite. Every edit is an
# exact, asserted replacement; the list below is the complete list of changes.
#   1. title block (title line and the round-3 sentence) replaced by the final header,
#      the gate banner and a derivation note;
#   2. section 1 (Prior-knowledge declaration) moved to sources/independence.md;
#   3. sections 10 and 11 (Responses to audits 1 and 2) moved to audits/;
#   4. eight cross-references to sections 1, 10 and 11 redirected to those files.
# Run: python3 -I make_final.py answer-3.md S04 [banner.md]
import sys, pathlib, re
src = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
out = pathlib.Path(sys.argv[2])
banner = pathlib.Path(sys.argv[3]).read_text(encoding='utf-8').strip() if len(sys.argv) > 3 else ''
FENCE = '`' * 3

# 1. title block
t0 = src.index("## 0. Run metadata")
title_old = src[:t0]
assert title_old.startswith("# P003.S04 — The Coulomb slice weight") and title_old.count("\n") == 4

# 2. section 1
i1 = src.index("## 1. Prior-knowledge declaration"); i2 = src.index("## 2. Setup")
assert src.count("## 1. Prior-knowledge declaration") == 1
sec0 = src[t0:i1]
sec1 = src[i1:i2]
assert sec1.endswith("---\n\n")
# 3. sections 10 and 11
i10 = src.index("## 10. Response to audit 1"); i11 = src.index("## 11. Response to audit 2")
assert src.count("## 10. Response to audit 1") == 1 and src.count("## 11. Response to audit 2") == 1
mid = src[i2:i10]
sec10 = src[i10:i11]; sec11 = src[i11:]
sec6 = mid[mid.index("## 6. Convergence check"):mid.index("## 7. Risk register")]
body = sec0 + mid

# 4. cross-references (prose only; verified below not to touch fenced code)
DECL = "the Prior-knowledge declaration (§1 of `answers/answer-3.md`, filed in `sources/independence.md`)"
reps = [
    ("As declared in §1, I noticed this after computing the coefficient.",
     f"As declared in {DECL}, I noticed this after computing the coefficient."),
    ("the smooth-potential second-cumulant estimate I declared in §1.",
     f"the smooth-potential second-cumulant estimate I declared in {DECL}."),
    ("- (a): yes. The mean and covariance are those declared in §1.",
     f"- (a): yes. The mean and covariance are those declared in {DECL}."),
    ("- (b): the erf form declared in §1 is reproduced.",
     f"- (b): the erf form declared in {DECL} is reproduced."),
    ("the response sections §10 and §11.",
     "the response sections §10 and §11 of `answers/answer-3.md` (filed as `audits/response-to-audit-1.md` and `audits/response-to-audit-2.md`)."),
    ("The frozen script was not edited; see §10. |",
     "The frozen script was not edited; see the Response to audit 1 (`audits/response-to-audit-1.md`). |"),
    ("The source of the corrections listed in §10;",
     "The source of the corrections listed in the Response to audit 1 (`audits/response-to-audit-1.md`);"),
    ("The source of the cleanup listed in §11;",
     "The source of the cleanup listed in the Response to audit 2 (`audits/response-to-audit-2.md`);"),
]
codeblocks_before = re.findall(FENCE + r'.*?' + FENCE, body, flags=re.S)
for a, b in reps:
    assert body.count(a) == 1, a
    body = body.replace(a, b)
assert re.findall(FENCE + r'.*?' + FENCE, body, flags=re.S) == codeblocks_before   # code untouched
prose = re.sub(FENCE + r'.*?' + FENCE, '', body, flags=re.S)
left = re.findall(r'§1(?!\d)(?!\.\d)|§10|§11', prose.replace('§10 and §11 of `answers/answer-3.md`', '').replace('(§1 of `answers/answer-3.md`', ''))
assert not left, left

header_new = "# P003.S04 — final\n\nThe Coulomb slice weight: finiteness and the hydrogen levels.\n\n"
if banner:
    header_new += "\n".join("> " + l if l else ">" for l in banner.split("\n")) + "\n\n"
header_new += (
    "This document is `answers/answer-3.md` (Claude Opus 5.5, round 3, 2026-11-26) with sections "
    "moved out by `assets/code/log/make_final.py`. Section numbers are those of answer-3. §1, the "
    "Prior-knowledge declaration, is in `sources/independence.md`, together with a copy of §6. §10 "
    "and §11, the Responses to audits 1 and 2, are in `audits/response-to-audit-1.md` and "
    "`audits/response-to-audit-2.md`. The only other edits redirect eight cross-references to those "
    "files. The directories `r3/code/` and `r3/out/` named in §0 are the solver's working "
    "directories; the files listed in §4 under `code/` and `out/` are in `assets/code/round-3/`.\n\n"
    "---\n\n")
final = header_new + body.rstrip("\n") + "\n"
(out / "final").mkdir(parents=True, exist_ok=True)
(out / "final" / "final.md").write_text(final, encoding='utf-8')
(out / "audits" / "response-to-audit-1.md").write_text(
    "# Response to audit 1 — P003.S04\n\nVerbatim §10 of `answers/answer-3.md` (round 3, 2026-11-26), "
    "unchanged from §10 of `answers/answer-2.md` (round 2, 2026-11-25), where it was first written. "
    "Reviewed by audit 2, which closed F1.1–F1.6.\n\n" + sec10.rstrip("\n") + "\n", encoding='utf-8')
(out / "audits" / "response-to-audit-2.md").write_text(
    "# Response to audit 2 — P003.S04\n\nVerbatim §11 of `answers/answer-3.md` (round 3, 2026-11-26). "
    "Not reviewed by an auditor: answer-3 was not audited.\n\n" + sec11.rstrip("\n") + "\n", encoding='utf-8')
pathlib.Path("sec1_verbatim.md").write_text(sec1[:-len("---\n\n")].rstrip("\n") + "\n", encoding='utf-8')
pathlib.Path("sec6_verbatim.md").write_text(sec6.rstrip("\n").rstrip("-").rstrip("\n") + "\n", encoding='utf-8')
print("final.md:", len(final), "chars,", final.count("\n"), "lines; title lines replaced:", title_old.count("\n"),
      "; sec1:", len(sec1), "chars; sec10:", len(sec10), "chars; sec11:", len(sec11),
      "chars; cross-refs redirected:", len(reps), "; code blocks unchanged:", len(codeblocks_before))
