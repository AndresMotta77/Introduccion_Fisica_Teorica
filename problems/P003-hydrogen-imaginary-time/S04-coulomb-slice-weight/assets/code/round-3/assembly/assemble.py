"""Assemble answer-3.md from r3/doc parts; insert tables from r3/out/make_tables.out and files verbatim."""
import re
base = '/home/claude/p003/r3'
parts = ['01_head.md', '02_deriv_ab.md', '03_deriv_c.md', '04_results_c.md', '05_verification.md', '06_tail.md', '07_response.md', '08_response2.md']
txt = ''.join(open(f'{base}/doc/{p}').read().rstrip('\n') + '\n\n' for p in parts)
mt = open(f'{base}/out/make_tables.out').read()
tables = {}
for b in re.split(r'\n(?=Table \d+\.)', '\n' + mt):
    m = re.match(r'Table (\d+)\.', b.strip())
    if m:
        tables[m.group(1)] = b.strip()
txt = re.sub(r'\{\{TABLE(\d+)\}\}', lambda mo: tables[mo.group(1)], txt)
def fil(mo):
    path = mo.group(1)
    content = open(f'{base}/{path}').read().rstrip('\n')
    assert '```' not in content, path
    lang = 'python' if path.endswith('.py') else ('diff' if path.endswith('.txt') else 'text')
    return f'`{path}`:\n\n```{lang}\n{content}\n```'
txt = re.sub(r'\{\{FILE:([^}]+)\}\}', fil, txt)
assert '{{' not in txt
open(f'{base}/answer-3.md', 'w').write(txt)
print(len(txt.splitlines()), 'lines', len(txt), 'chars')
