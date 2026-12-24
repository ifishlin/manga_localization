# -*- coding: utf-8 -*-
"""檢查 EP1 日文配音稿：190 格一一對應、(pause) 位置數量、字數 vs budget_chars。
usage: python3 ja_check.py [--write out.csv]
"""
import csv, re, sys, importlib.util

BUDGET = '/Volumes/Fish/personal/fit_en_work/EP1_ja/budget.csv'
spec = importlib.util.spec_from_file_location('d', '/private/tmp/claude-501/s/144943756547/scratchpad/ja_script_draft.py')
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
S = d.S

def cnt(s):
    s = s.replace('(pause)', '')
    return len(re.findall(r'[\u3040-\u30ff\u4e00-\u9fff\u3005\u30fc\u3005\u4e00-\u9fffA-Za-z0-9]', s))

rows = list(csv.DictReader(open(BUDGET)))
cids = [r['cid'] for r in rows]
missing = [c for c in cids if c not in S]
extra = [c for c in S if c not in cids]
print('rows', len(rows), 'missing', missing, 'extra', extra)

over = []; warn = []; pause_bad = []
out = []
for r in rows:
    cid = r['cid']; t = S.get(cid, '')
    zh_p = r['zh'].count('（停）'); ja_p = t.count('(pause)')
    if zh_p != ja_p:
        pause_bad.append((cid, zh_p, ja_p))
    c = cnt(t); b = int(r['budget_chars'])
    ratio = c / b if b else 0
    if c > b: over.append((cid, c, b, round(ratio, 2)))
    elif ratio > 0.92: warn.append((cid, c, b, round(ratio, 2)))
    out.append((cid, t, c, b))
print('pause mismatch', pause_bad)
print('OVER', over)
print('>92%', warn)
tot = sum(o[2] for o in out); totb = sum(o[3] for o in out)
print('total chars', tot, 'total budget', totb, round(tot/totb, 2))
if '--write' in sys.argv:
    p = sys.argv[sys.argv.index('--write') + 1]
    with open(p, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['cid', 'text', 'chars', 'budget_chars', 'note'])
        for cid, t, c, b in out:
            w.writerow([cid, t, c, b, ''])
    print('wrote', p)
