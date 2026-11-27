# extract_tags.py -- list every provenance tag in final.md outside fenced code and outside
# math, with the section it sits in, the nearest equation tag on the same or a preceding
# line, and a snippet. Tags in this answer are written as plain brackets: [D], [S], [V],
# [R], [A], [A1]..., [N], [?].
# Run: python3 -I extract_tags.py S04/final/final.md
import re, sys
FENCE = '`' * 3
lines = open(sys.argv[1], encoding='utf-8').read().split('\n')
sec = ''; infence = False; indisp = False; lasteq = ''
TAG = re.compile(r'(?<![\w`])\[(D|S|V|R|A\d?|N|\?)\](?![\w(])')
for n, l in enumerate(lines, 1):
    if l.startswith(FENCE):
        infence = not infence; continue
    if infence: continue
    if l.strip() == '$$':
        indisp = not indisp; continue
    m = re.findall(r'\\tag\{([^}]+)\}', l)
    if m: lasteq = m[-1]
    if indisp: continue
    if l.startswith('#'): sec = l.lstrip('#').strip()[:40]
    lm = re.sub(r'`[^`]*`', lambda x: ' ' * len(x.group(0)), l)
    lm = re.sub(r'\$[^$]*\$', lambda x: ' ' * len(x.group(0)), lm)
    for t in TAG.finditer(lm):
        snip = re.sub(r'\s+', ' ', l[t.end():t.end() + 100]).strip()
        print(f"{n}\t{sec}\t{lasteq}\t{t.group(1)}\t{snip}")
