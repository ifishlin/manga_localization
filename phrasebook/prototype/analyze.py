#!/usr/bin/env python3
"""EP1–EP5 中文旁白：口頭禪統計。"""
import json, re, collections
OUT = '/private/tmp/claude-501/s/144943756547/scratchpad/deai'
corpus = json.load(open(OUT + '/corpus_raw.json', encoding='utf-8'))
narr = [(ep, path, s) for ep, path, key, s in corpus if key == 'narration']
# 去重（storyboard 內同一格可能出現多次）
seen = set(); lines = []
for ep, path, s in narr:
    k = (ep, s)
    if k in seen: continue
    seen.add(k); lines.append((ep, path, s))
byep = collections.Counter(ep for ep, _, _ in lines)
print('narration lines per ep:', dict(byep))
json.dump(lines, open(OUT + '/narration_zh.json', 'w', encoding='utf-8'), ensure_ascii=False)

def find(pat):
    hits = [(ep, s) for ep, _, s in lines if re.search(pat, s)]
    c = collections.Counter(ep for ep, _ in hits)
    return hits, c

for pat in [r'本身.{0,3}就是.{0,4}問題', r'本身就是', r'這本身', r'問題']:
    hits, c = find(pat)
    print(f'\n== /{pat}/  共 {len(hits)} 行  {dict(c)}')
    for ep, s in hits[:12]: print('  ', ep, s[:60].replace('\n',' '))

# 常見句型／口頭禪：抓 4～8 字的常見片段（跨集出現）
text = {ep: '。'.join(s for e, _, s in lines if e == ep) for ep in byep}
grams = collections.defaultdict(lambda: collections.Counter())
for ep, t in text.items():
    t = re.sub(r'[（）()「」『』，。、？！：；…\s\d]', '|', t)
    for seg in t.split('|'):
        for n in range(4, 9):
            for i in range(len(seg) - n + 1):
                grams[seg[i:i+n]][ep] += 1
rows = []
for g, c in grams.items():
    tot = sum(c.values()); eps = len(c)
    if tot >= 4 and eps >= 2: rows.append((tot, eps, g, dict(c)))
# 去掉被更長片段完全包含且次數相同的
rows.sort(key=lambda r: (-r[0], -len(r[2])))
kept = []
for tot, eps, g, c in rows:
    if any(g in kg and kt == tot for kt, _, kg, _ in kept): continue
    kept.append((tot, eps, g, c))
print('\n== 跨集重複片段（總次數≥4、出現在≥2集），前 60：')
for tot, eps, g, c in kept[:60]:
    print(f'  {tot:3d}x {eps}集  {g}  {c}')
