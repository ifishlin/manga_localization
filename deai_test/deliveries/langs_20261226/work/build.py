"""把舊稿拼到 stickman 的句子上。用法：python3 build.py 1|2  → EPx_base.csv"""
import csv, re, sys, json, collections
e = sys.argv[1]
F = '/Volumes/Fish/personal/fit_en_work'
M = f'/Volumes/Fish/personal/manga_localization/Episode0{e}/localization_output'
OUT = f'/private/tmp/claude-501/s/144943756547/scratchpad/langs/EP{e}_base.csv'
key = lambda s: re.sub(r'[^\w]', '', s.replace('（停）', ''))   # 只留字，去標點、（停）
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))

S = rd(f'{F}/langs/EP{e}/送出/EP{e}_外語稿.csv')
bycell = rd(f'{M}/narration_en_by_cell.csv')
tracks = {k: {r['cid']: r for r in rd(f'{F}/EP{e}{s}/script.csv')} for k, s in (('en', ''), ('ja', '_ja'), ('de', '_de'))}
subs = {}
for loc, k in (('ja-JP', 'ja'), ('de-DE', 'de'), ('es-419', 'es')):
    d = collections.defaultdict(list)
    for r in rd(f'{M}/subtitles/drafts/{loc}_draft.csv'):
        ids = [x for x in re.split(r'[\s+]+', r['source_line_ids'].strip()) if x]
        r['merged'] = len(ids) > 1
        d[ids[0]].append(r)   # 合併 cue 掛在第一行，之後手動分
    subs[k] = d
# 舊行：依格分組（保留順序）
lines_by_cell = collections.defaultdict(list)
for r in bycell:
    r['lid'] = re.sub(r'\s*\(\d/\d\)$', '', r['line_id']); r['part'] = r['line_id'][len(r['lid']):].strip()
    lines_by_cell[r['cell']].append(r)
rows_by_cell = collections.defaultdict(list)
for r in S: rows_by_cell[r['id'].split('#')[0]].append(r)

def sent_split(t, lang):
    """回傳可切點（字元位置）清單"""
    if lang == 'ja':
        pts = [m.end() for m in re.finditer(r'[。！？]', t)]
        pts += [m.start() for m in re.finditer(r'\(pause\) ', t)]
    else:
        pts = [m.end() for m in re.finditer(r'[.!?]["”)]?\s+(?=[A-ZÄÖÜ¿¡"“(])', t)]
    pts = sorted(set(p for p in pts if 0 < p < len(t)))
    return pts

def split_n(t, n, weights, lang):
    """把 t 切成 n 段，切點儘量對準 weights 的比例；回傳 (段落清單, 是否順利)"""
    if n == 1: return [t], True
    pts = sent_split(t, lang)
    tot = sum(weights); L = len(t)
    targets = []; acc = 0
    for w in weights[:-1]:
        acc += w; targets.append(L * acc / tot)
    chosen = []; ok = True
    avail = list(pts)
    for tg in targets:
        cand = [p for p in avail if (not chosen or p > chosen[-1])]
        if not cand: ok = False; chosen.append(None); continue
        p = min(cand, key=lambda x: abs(x - tg)); chosen.append(p)
    segs = []; prev = 0
    for p in chosen:
        if p is None: segs.append(''); continue
        segs.append(t[prev:p].rstrip() if lang != 'ja' else t[prev:p]); prev = p
    segs.append(t[prev:])
    return segs, ok

OVR = {
 ('2','ja','S05-10'): ['(pause) 顔を上げると、', 'あの星がさらに明るい。'],
 ('2','ja','S11-8b'): ['大きいのは必死、', '小さいのは潜れば平気。'],
 ('2','en','S14-4'): ['It\'s about 110 miles wide, half under land, half under the sea,', 'buried under over half a mile of rock, so standing on it, you\'d never know.', 'The only sign: a ring of natural wells along its edge.'],
}
out = []
stat = collections.Counter()
for r in S:
    cid, idx = r['id'].split('#'); idx = int(idx)
    rows = rows_by_cell[cid]; lines = lines_by_cell.get(cid, [])
    zs = ''.join(key(x['中文']) for x in rows); zl = ''.join(key(x['source_zh']) for x in lines)
    cell_changed = zs != zl
    rec = dict(ep=r['ep'], id=r['id'], cid=cid, idx=idx, zh=r['中文'], cell_changed=int(cell_changed), row_changed=0,
               en='', track_en='', track_ja='', track_de='', sub_ja='', sub_de='', sub_es='', flags='', old_en='', old_track_en='', old_track_ja='', old_track_de='', old_sub_ja='', old_sub_de='', old_sub_es='')
    flags = []
    # ---- en & subs：以舊行對齊 ----
    # 位置區間
    rpos = []; a = 0
    for x in rows: b = a + len(key(x['中文'])); rpos.append((a, b)); a = b
    lpos = []; a = 0
    for x in lines: b = a + len(key(x['source_zh'])); lpos.append((a, b)); a = b
    ra, rb = rpos[idx - 1]
    if not cell_changed:
        # 本列涵蓋哪些舊行
        cover = [i for i, (la, lb) in enumerate(lpos) if la < rb and lb > ra]
        if all(lpos[i][0] >= ra and lpos[i][1] <= rb for i in cover):
            rec['en'] = ' '.join(lines[i]['target_en_us'].strip() for i in cover)
            cues = {k: [] for k in subs}
            seen = set()
            for i in cover:
                lid = lines[i]['lid']
                if lid in seen: continue
                seen.add(lid)
                for k in subs: cues[k] += subs[k].get(lid, [])
            for k in subs:
                rec['sub_' + k] = (' ').join(c['subtitle_text'].replace('\n', ' ') for c in cues[k])
            if any(lines[i]['part'] for i in cover): flags.append('跨格行')
            if any(c.get('merged') for k in cues for c in cues[k]): flags.append('合併cue')
        else:
            # 舊行比列粗：要把舊行的英文切開
            flags.append('舊行較粗需切')
            segs_en = []; subtxt = {k: [] for k in subs}
            for i in cover:
                la, lb = lpos[i]
                inrows = [j for j, (xa, xb) in enumerate(rpos) if xa < lb and xb > la]
                w = [min(rpos[j][1], lb) - max(rpos[j][0], la) for j in inrows]
                segs, ok = split_n(lines[i]['target_en_us'].strip(), len(inrows), w, 'en')
                if not ok: flags.append('en切不開')
                segs_en.append(segs[inrows.index(idx - 1)])
                lid = lines[i]['lid']
                for k in subs:
                    cs = subs[k].get(lid, [])
                    # 依比例分配 cue
                    n = len(inrows); m = len(cs)
                    if m == 0: continue
                    # 累積權重 → cue 區段
                    tot = sum(w); bounds = []; acc = 0
                    for ww in w: acc += ww; bounds.append(round(m * acc / tot))
                    j = inrows.index(idx - 1); s0 = bounds[j - 1] if j else 0; s1 = bounds[j]
                    subtxt[k] += [c['subtitle_text'].replace('\n', ' ') for c in cs[s0:s1]]
                    flags.append(f'sub_{k}依比例分cue')
            rec['en'] = ' '.join(s for s in segs_en if s)
            for k in subs: rec['sub_' + k] = ' '.join(subtxt[k])
    else:
        # 格有改：逐列試對（列 = 某連續舊行的合併）
        hit = None
        for i in range(len(lines)):
            acc = ''
            for j in range(i, len(lines)):
                acc += key(lines[j]['source_zh'])
                if acc == key(r['中文']): hit = (i, j); break
                if len(acc) > len(key(r['中文'])): break
            if hit: break
        if hit:
            i, j = hit
            rec['en'] = ' '.join(lines[x]['target_en_us'].strip() for x in range(i, j + 1))
            seen = set()
            for k in subs:
                cs = []
                for x in range(i, j + 1):
                    lid = lines[x]['lid']
                    if (k, lid) in seen: continue
                    seen.add((k, lid)); cs += subs[k].get(lid, [])
                rec['sub_' + k] = ' '.join(c['subtitle_text'].replace('\n', ' ') for c in cs)
            flags.append('格有改但本列沒改')
        else:
            rec['row_changed'] = 1
            rec['old_en'] = ' / '.join(x['target_en_us'] for x in lines)
            for k in subs:
                rec['old_sub_' + k] = ' / '.join(c['subtitle_text'].replace('\n', ' ') for x in lines for c in subs[k].get(x['lid'], []))
    # ---- tracks ----
    for k in ('en', 'ja', 'de'):
        t = tracks[k].get(cid)
        if not t: flags.append(f'track_{k}無此格'); continue
        txt = re.sub(r'\s*\n\s*', ' ', t['text' if k != 'en' else 'en'].strip())
        if cell_changed:
            rec['old_track_' + k] = txt; continue
        w = [len(key(x['中文'])) for x in rows]
        if (e, k, cid) in OVR: segs, ok = OVR[(e, k, cid)], True; flags.append(f'track_{k}手切')
        else: segs, ok = split_n(txt, len(rows), w, k)
        if not ok: flags.append(f'track_{k}切不開')
        rec['track_' + k] = segs[idx - 1]
        if len(rows) > 1: flags.append(f'track_{k}已切')
    rec['flags'] = '；'.join(dict.fromkeys(flags))
    stat['cell_changed' if cell_changed else 'same'] += 1
    stat['row_changed'] += rec['row_changed']
    out.append(rec)
with open(OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(f'EP{e}', dict(stat))
# 檢查：拼回去是否一字不差
for k in ('en', 'ja', 'de'):
    bad = 0
    for cid, rows in rows_by_cell.items():
        recs = [x for x in out if x['cid'] == cid]
        if recs[0]['cell_changed']: continue
        j = (' ' if k != 'ja' else '').join(x['track_' + k] for x in recs)
        orig = re.sub(r'\s*\n\s*', ' ', tracks[k][cid]['text' if k != 'en' else 'en'].strip())
        if j != orig: bad += 1; print('  拼回不符', k, cid, '|', j[:60], '|', orig[:60])
    print(f'  track_{k} 拼回檢查：不符 {bad}')
for x in out:
    if x['flags'] and ('切不開' in x['flags'] or '依比例' in x['flags'] or '跨格行' in x['flags']): print('  注意', x['id'], x['flags'])
