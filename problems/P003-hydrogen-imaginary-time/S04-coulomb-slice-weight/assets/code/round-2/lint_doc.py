"""lint_doc.py -- round 2 presentation checks on answer-2.md (outside fenced code blocks)."""
import re, sys
txt = open('answer-2.md').read()
# remove fenced code
prose = re.sub(r'```.*?```', '', txt, flags=re.S)
tags = set(re.findall(r'\\tag\{([A-C0-9.][0-9a-z.]*)\}', prose))
refs = set(re.findall(r'\(([ABC]\d+[a-c]?|0\.1)\)', prose))
print("tags:", len(tags), " unresolved references:", sorted(refs - tags))
# references to (C11) near 'uncertainty'
for m in re.finditer(r'uncertaint[^.]{0,80}\(C11\)|\(C11\)[^.]{0,40}uncertaint', prose):
    print("C11-uncertainty context:", m.group(0)[:120])
# superseded symbols (outside code spans)
noinline = re.sub(r'`[^`]*`', '', prose)
old = {r'P_u': 'P_u', r'\\rm\b': r'\rm', r'E_\{\\mathrm q\}': 'E_q', r'V_\{\\max\}': 'V_max', r'\\kappa_1': 'kappa_1',
       r'\\lambda_0': 'lambda_0', r'U_R': 'U_R', r'\$m\$-point': 'm-point', r'R\(r\'\)': "R(r')", r'\\mathbb 1': 'mathbb 1',
       r'\\square': 'square', r'\(W_lR\)': 'W_lR', r'g_s\(': 'g_s', r'\\theta\^': 'theta^'}
for pat, name in old.items():
    hits = [m.start() for m in re.finditer(pat, noinline)]
    if hits:
        print(f"leftover {name}: {len(hits)} e.g. ...{noinline[max(0,hits[0]-60):hits[0]+40]!r}")
# underscores outside math and inline code
nomath = re.sub(r'\$\$.*?\$\$', '', noinline, flags=re.S)
nomath = re.sub(r'\$[^$\n]*\$', '', nomath)
us = [m.start() for m in re.finditer(r'_', nomath)]
print("underscores outside math/code:", len(us))
for k in us[:10]:
    print("   ", repr(nomath[max(0,k-50):k+30]))
# pipes inside math in table rows
bad = []
for line in prose.split('\n'):
    if line.startswith('|'):
        for m in re.finditer(r'\$[^$]*\$', line):
            if '|' in m.group(0):
                bad.append(m.group(0))
print("table-row math containing '|':", len(bad), bad[:3])
