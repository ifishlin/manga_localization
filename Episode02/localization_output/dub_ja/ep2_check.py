# -*- coding: utf-8 -*-
"""EP2 日文配音稿檢查：151 格對應、(pause) 數量、字數（含標點、不含 (pause)）≤ 90% budget_chars。
usage: python3 -I ep2_check.py [--write out.csv]"""
import csv, re, sys, importlib.util
BUDGET = '/Volumes/Fish/personal/fit_en_work/EP2_ja/budget.csv'
spec = importlib.util.spec_from_file_location('d', '/private/tmp/claude-501/s/144943756547/scratchpad/ep2_ja_draft.py')
d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d); S = d.S
def cnt(s):  # stickman 的算法：含標點，不含 (pause) 及其後空格
    return len(s.replace('(pause) ', '').replace('(pause)', ''))
rows = list(csv.DictReader(open(BUDGET)))
cids = [r['cid'] for r in rows]
print('rows', len(rows), 'missing', [c for c in cids if c not in S], 'extra', [c for c in S if c not in cids])
pb = []; over = []; out = []
for r in rows:
    t = S.get(r['cid'], ''); b = int(r['budget_chars']); c = cnt(t)
    if r['zh'].count('（停）') != t.count('(pause)'): pb.append(r['cid'])
    if c > 0.9 * b: over.append((r['cid'], c, b, round(c / b, 2)))
    out.append((r['cid'], t, c, b))
print('pause mismatch', pb)
print('>90%:', over)
print('total', sum(o[2] for o in out), '/', sum(o[3] for o in out), round(sum(o[2] for o in out) / sum(o[3] for o in out), 2))
if '--write' in sys.argv:
    p = sys.argv[sys.argv.index('--write') + 1]
    with open(p, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['cid', 'text', 'chars', 'budget_chars', 'note'])
        for o in out: w.writerow([o[0], o[1], o[2], o[3], ''])
    print('wrote', p)
