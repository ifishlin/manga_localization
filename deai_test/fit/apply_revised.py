#!/usr/bin/env python3
"""把 revised_cells.csv 套進 script.csv（測試副本），核對 (pause) 數量＝潤過中文的（停）數量、字數 ≤ 0.9×budget。用法：apply_revised.py <lang>"""
import csv, sys, pathlib, collections
lang = sys.argv[1]
d = pathlib.Path(__file__).parent / f'EP1_{lang}'
tcol = 'en' if lang == 'en' else 'text'; ncol = 'words' if lang == 'en' else 'chars'; bcol = 'budget_words' if lang == 'en' else 'budget_chars'
zh = collections.defaultdict(list)
for r in csv.DictReader(open(pathlib.Path(__file__).parents[2] / 'phrasebook/changes/EP1_zh_20261225_full.csv', encoding='utf-8')):
    zh[r['cid']].append(r['text'])
rev = {r['cid']: r for r in csv.DictReader(open(d / 'revised_cells.csv', encoding='utf-8'))}
rows = list(csv.DictReader(open(d / 'script.csv', encoding='utf-8')))
probs = []; n = 0
for r in rows:
    if r['cid'] in rev:
        new = rev[r['cid']]['text_new']
        if new != r[tcol]:
            r[tcol] = new; n += 1
            r['note'] = ('去AI腔中文改寫 ' + rev[r['cid']].get('note', '')).strip()
            r['changed'] = 'yes' if 'changed' in r else r.get('changed', '')
        cnt = len(new.replace('(pause)', '').split()) if lang == 'en' else len(new.replace('(pause) ', '').replace('(pause)', ''))
        r[ncol] = str(cnt)
        cap = 0.9 * float(r[bcol]) if r[bcol] else 0
        if cap and cnt > cap: probs.append(f"{r['cid']} 超預算 {cnt} > {cap:.0f}")
        zp = ''.join(zh.get(r['cid'], [])).count('（停）')
        if new.count('(pause)') != zp: probs.append(f"{r['cid']} (pause) {new.count('(pause)')} ≠ 中文（停）{zp}")
with open(d / 'script.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print(f"{lang}: 套進 {n} 格；problems {len(probs)}"); [print('  ', p) for p in probs]
