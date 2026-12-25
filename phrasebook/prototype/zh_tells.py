#!/usr/bin/env python3
"""中文旁白 AI 腔偵測器原型：口頭禪、集內與跨集重複、句型。輸入 narration_zh.json。"""
import json, re, collections, sys
OUT = '/private/tmp/claude-501/s/144943756547/scratchpad/deai'
lines = json.load(open(OUT + '/narration_zh.json', encoding='utf-8'))
EPS = sorted({ep for ep, _, _ in lines}, key=lambda e: int(e[2:]))

# 1. 口頭禪／轉場句型（手動種子表，之後由歷史資料庫累積）
TICS = {
 '轉場口頭禪': [r'就在這時候', r'就在這時', r'這時候，?你', r'與此同時', r'說時遲', r'好，?(知識|科普|故事)講完', r'我們先暫停', r'先暫停一下', r'回到.{0,6}的你'],
 '預告式開頭': [r'先說(一個|清楚|好)', r'不過話要?說清楚', r'話說回來', r'順便一提', r'順帶一提', r'老實說', r'說真的', r'其實啊', r'其實呢'],
 '翻譯／解釋標籤': [r'翻譯成人話', r'換句話說', r'也就是說', r'簡單來說', r'用.{0,4}的話來說', r'這叫做?'],
 '結論／收尾標籤': [r'得出了?一個結論', r'這就是為什麼', r'這也是為什麼', r'從這一刻起', r'就這樣.{0,4}了', r'登場了', r'一切.{0,3}都', r'故事還沒完'],
 '誇張形容': [r'得不得了', r'一清二楚', r'清清楚楚', r'少得可憐', r'多得嚇人', r'熱鬧得很', r'不得了'],
 '比喻後加解釋': [r'像.{2,14}一樣[，。]', r'整整齊齊', r'像是?排練過'],
 '三連對稱': [r'(同時.{1,4}){3}', r'(一邊.{1,6}){2}', r'(不是.{1,8}){2}而是'],
 '保留語氣': [r'並不是每一次', r'不一定', r'嚴格來講', r'嚴格來說', r'某種程度上', r'很可能', r'說不定'],
}

def sents(s):
    return [x for x in re.split(r'[。！？]', s.replace('（停）', '')) if x.strip()]

report = []
tic_hits = collections.defaultdict(lambda: collections.defaultdict(list))  # cat -> pat -> [(ep, line)]
for ep, path, s in lines:
    for cat, pats in TICS.items():
        for p in pats:
            if re.search(p, s): tic_hits[cat][p].append((ep, s))
print('== 1. 口頭禪／句型（次數，每集分布）')
for cat, d in tic_hits.items():
    tot = sum(len(v) for v in d.values())
    print(f'\n[{cat}] 共 {tot}')
    for p, v in sorted(d.items(), key=lambda kv: -len(kv[1])):
        c = collections.Counter(e for e, _ in v)
        print(f'  {len(v):3d}  /{p}/  ' + ' '.join(f'{e}:{c[e]}' for e in EPS if c[e]))

# 2. 集內重複的 5～10 字片段（同一集內出現 ≥3 次），排除數字與標點
print('\n== 2. 集內重複片段（同集 ≥3 次）')
for ep in EPS:
    t = '|'.join(s for e, _, s in lines if e == ep)
    t = re.sub(r'[（）()「」『』，。、？！：；…\s\d〇一二三四五六七八九十百千萬億]', '|', t)
    g = collections.Counter()
    for seg in t.split('|'):
        for n in range(5, 11):
            for i in range(len(seg) - n + 1): g[seg[i:i+n]] += 1
    rows = [(c, s) for s, c in g.items() if c >= 3]
    rows.sort(key=lambda r: (-r[0], -len(r[1])))
    kept = []
    for c, s in rows:
        if any(s in k and kc == c for kc, k in kept): continue
        kept.append((c, s))
    print(f'  {ep}: ' + '、'.join(f'{s}×{c}' for c, s in kept[:12]))

# 3. 每行的「（停）＋短句收尾」節奏：以（停）結尾或（停）後只剩 ≤8 字
print('\n== 3. 「鋪陳＋（停）＋短收尾」節奏')
for ep in EPS:
    L = [s for e, _, s in lines if e == ep]
    n_pause = sum('（停）' in s for s in L)
    short_tail = sum(1 for s in L if '（停）' in s and len(re.sub(r'[，。！？]', '', s.split('（停）')[-1])) <= 10)
    print(f'  {ep}: {len(L)} 行，{n_pause} 行有（停），其中 {short_tail} 行是（停）後 ≤10 字的收尾')

# 4. 句長變化度
print('\n== 4. 句長（字）平均／標準差（越小越像節拍器）')
import statistics
for ep in EPS:
    ss = [len(x) for e, _, s in lines if e == ep for x in sents(s)]
    print(f'  {ep}: 平均 {statistics.mean(ss):.1f}，標準差 {statistics.pstdev(ss):.1f}，句數 {len(ss)}')
