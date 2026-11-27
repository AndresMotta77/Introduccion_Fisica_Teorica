"""
lint_doc.py -- presentation checks on an assembled answer (round 3).

Usage:  python3 lint_doc.py <answer.md>     exit status 1 if any defect is found.

Round-2 checks (kept): equation tags and unresolved references; underscores
outside math and code; '|' inside math in table rows.
Round-3 checks (audit 2, F2.1), all outside fenced code unless stated:
 L1  fenced code blocks whose content occurs more than once (F2.1(1)).
 L2  backslashes in prose outside $...$, $$...$$ and inline code; a '\\|' inside a
     table row is allowed, since a markdown table needs it for a literal bar (F2.1(3)).
 L3  symbols retired in round 2 (audit F1.5/F1.6) outside their history contexts.
     Allowed contexts: symbol-table rows that mention r2, and the response
     sections 10 and 11, which name the old symbols on purpose (F2.1(2)).
 L4  prose paragraphs of more than 80 characters that occur more than once.
Would catch: a file placeholder expanded twice; a stray escape such as \\" ;
  a retired multi-character symbol used in its old role; a pasted paragraph repeated.
Would not catch: a single-letter symbol (R, s, u, m, P, C, gamma, theta, kappa)
  reused in a retired meaning, since those letters keep other meanings and
  only a reader can tell which is meant; two copies of a block that differ in
  even one character; a backslash error inside math.
"""
import re
import sys
from collections import Counter

FENCE = '`' * 3   # built at run time so this file can itself be shown in a fenced block

path = sys.argv[1]
txt = open(path).read()
ndef = 0

# ---- round-2 checks ----
prose = re.sub(FENCE + r'.*?' + FENCE, '', txt, flags=re.S)
tags = set(re.findall(r'\\tag\{([A-C0-9.][0-9a-z.]*)\}', prose))
refs = set(re.findall(r'\(([ABC]\d+[a-c]?|0\.1)\)', prose))
unres = sorted(refs - tags)
print(f"tags: {len(tags)}  unresolved references: {unres}")
ndef += len(unres)
noinline = re.sub(r'`[^`]*`', '', prose)
nomath = re.sub(r'\$\$.*?\$\$', '', noinline, flags=re.S)
nomath = re.sub(r'\$[^$\n]*\$', '', nomath)
us = len(re.findall(r'_', nomath))
print(f"underscores outside math/code: {us}")
ndef += us
bad = [m.group(0) for line in prose.split('\n') if line.startswith('|')
       for m in re.finditer(r'\$[^$]*\$', line) if '|' in m.group(0)]
print(f"table-row math containing '|': {len(bad)}")
ndef += len(bad)

# ---- L1 duplicate fenced blocks ----
blocks = re.findall(FENCE + r'[a-z]*\n(.*?)' + FENCE, txt, flags=re.S)
dups = [(b.split('\n', 2)[:2], n) for b, n in Counter(blocks).items() if n > 1]
print(f"L1 fenced blocks: {len(blocks)}; contents occurring more than once: {len(dups)}")
for head, n in dups:
    print(f"   x{n}: {head}")
ndef += len(dups)

# ---- line-wise scan with section tracking (L2, L3) ----
# Fenced code and display math are blanked (newlines kept, so line numbers stay right).
blank = lambda m: '\n'*m.group(0).count('\n')
nofence = re.sub(FENCE + r'.*?' + FENCE, blank, txt, flags=re.S)
nodisp = re.sub(r'\$\$.*?\$\$', blank, nofence, flags=re.S)
retired = {r'P_u': 'P_u', r'\\rm\b': r'\rm', r'E_\{\\mathrm q\}': 'E_q', r'V_\{\\max\}': 'V_max',
           r'\\kappa_1': 'kappa_1', r'\\lambda_0': 'lambda_0', r'U_R': 'U_R', r'\$m\$-point': 'm-point',
           r"R\(r'\)": "R(r')", r'\\mathbb 1': 'mathbb 1', r'\\square': 'square', r'\(W_lR\)': 'W_lR',
           r'g_s\(': 'g_s', r'\\theta\^': 'theta^'}
l2 = []; l3 = []; l3_allowed = 0
section = None
for i, (L, Ld) in enumerate(zip(nofence.split('\n'), nodisp.split('\n')), 1):
    m = re.match(r'## (\d+)\.', L)
    if m:
        section = int(m.group(1))
    # L2: prose only (no fenced code, display math, inline math or inline code)
    Lm = re.sub(r'`[^`]*`', '', Ld)
    Lm = re.sub(r'\$[^$]*\$', '', Lm)
    for mm in re.finditer(r'\\', Lm):
        if L.startswith('|') and Lm[mm.start() + 1:mm.start() + 2] == '|':
            continue
        l2.append((i, Lm[max(0, mm.start() - 40):mm.start() + 25]))
    # L3: everything outside fenced code and inline code, math included
    Lc = re.sub(r'`[^`]*`', '', L)
    for pat, name in retired.items():
        for mm in re.finditer(pat, Lc):
            if section in (10, 11) or (L.startswith('| $') and 'r2' in L):
                l3_allowed += 1
            else:
                l3.append((i, name, Lc[max(0, mm.start() - 50):mm.start() + 30]))
print(f"L2 backslashes in prose outside math/code (table '\\|' excepted): {len(l2)}")
for i, ctx in l2[:20]:
    print(f"   line {i}: {ctx!r}")
print(f"L3 retired symbols outside history contexts: {len(l3)} (in history contexts: {l3_allowed})")
for i, name, ctx in l3[:20]:
    print(f"   line {i}: {name}: {ctx!r}")
ndef += len(l2) + len(l3)

# ---- L4 repeated prose paragraphs ----
paras = [p.strip() for p in re.split(r'\n\s*\n', prose) if len(p.strip()) > 80]
rep = [(p[:70], n) for p, n in Counter(paras).items() if n > 1]
print(f"L4 prose paragraphs (>80 chars): {len(paras)}; occurring more than once: {len(rep)}")
for head, n in rep:
    print(f"   x{n}: {head!r}")
ndef += len(rep)

print(f"defects: {ndef}")
sys.exit(1 if ndef else 0)
