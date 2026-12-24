# -*- coding: utf-8 -*-
"""檢查「中文長度德文稿」草稿：格數對應、(pause) 數量、每格 ≤ 0.9×budget_chars。
用法：python3 de_check.py <base.json> <draft.py> [--write script.csv]
字數算法（與製作端一致）：含空格與標點，不含 (pause) 標記。
"""
import json, sys, csv, importlib.util, re

base_path, draft_path = sys.argv[1], sys.argv[2]
write = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == '--write' else None
base = json.load(open(base_path))
spec = importlib.util.spec_from_file_location('d', draft_path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D = m.D
N = getattr(m, 'NOTE', {})

def n(s): return len(s.replace('(pause) ', '').replace('(pause)', ''))

bad = 0; tot = 0; totb = 0
missing = [r['cid'] for r in base if r['cid'] not in D]
extra = [c for c in D if c not in {r['cid'] for r in base}]
if missing: print('MISSING', missing); bad += 1
if extra: print('EXTRA', extra); bad += 1
rows = []
for r in base:
    c = r['cid']; t = D.get(c, ''); b = r['budget']; L = n(t); tot += L; totb += b
    zp = r['zh'].count('（停）'); dp = t.count('(pause)')
    probs = []
    if L > int(b * 0.9): probs.append(f'OVER {L}>{int(b*0.9)} (budget {b})')
    if zp != dp: probs.append(f'PAUSE zh{zp} de{dp}')
    if re.search(r'\bkm\b|km/h|°|\d+\.\d|%', t): probs.append('TTS-ABBR')
    if re.search(r'\bIhnen\b|\bIhre[rsmn]?\b', t): probs.append('FORM?')
    if probs: bad += 1; print(c, '|', '; '.join(probs), '|', t)
    rows.append({'cid': c, 'text': t, 'chars': L, 'budget_chars': b, 'note': N.get(c, '')})
print(f'cells {len(base)}, problems {bad}, total chars {tot}/{totb} = {tot/totb:.0%}')
if write and bad == 0:
    with open(write, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['cid', 'text', 'chars', 'budget_chars', 'note'])
        w.writeheader(); w.writerows(rows)
    print('written', write)
