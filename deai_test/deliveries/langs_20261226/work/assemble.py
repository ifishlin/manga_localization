"""組出 收回/EPx_外語稿.csv、改動清單、報告。用法：python3 assemble.py 1"""
import csv, sys, glob, re, json, collections, datetime
e = sys.argv[1]; EP = f'EP{e}'
OUTDIR = sys.argv[2] if len(sys.argv) > 2 else f'/private/tmp/claude-501/s/144943756547/scratchpad/langs/out_{EP}'
F = '/Volumes/Fish/personal/fit_en_work'
D = '/private/tmp/claude-501/s/144943756547/scratchpad/langs'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))
S = rd(f'{F}/langs/{EP}/送出/{EP}_外語稿.csv')
filled = rd(f'{D}/{EP}_filled.csv')
assert len(S) == len(filled)
COLS = ['en', 'track_en', 'track_ja', 'track_de', 'sub_ja', 'sub_de', 'sub_es']
LANGN = {'en': '正式英文配音稿', 'track_en': '國際版英文音軌', 'track_ja': '國際版日文音軌', 'track_de': '國際版德文音軌', 'sub_ja': '日文字幕', 'sub_de': '德文字幕', 'sub_es': '西文字幕'}
final = {}; deai = {}; before = {}; after = {}
for c in COLS:
    vs = sorted(glob.glob(f'{D}/{EP}_{c}_v*.csv'), key=lambda p: int(re.search(r'_v(\d+)\.csv', p).group(1)))
    src = vs[-1] if vs else f'{D}/{EP}_{c}_lines.csv'
    final[c] = {int(r['lid']): r['text'] for r in rd(src)}
    ch = {}
    for p in sorted(glob.glob(f'{D}/{EP}_{c}_changes*.csv'), key=lambda p: int(re.search(r'changes(\d+)', p).group(1))):
        for r in rd(p):
            lid = int(r['lid'])
            if lid in ch: ch[lid]['new'] = r['new']; ch[lid]['reason'] += '；' + r['reason']
            else: ch[lid] = dict(r)
    deai[c] = {k: v for k, v in ch.items() if v['old'] != v['new']}
    cks = sorted(glob.glob(f'{D}/{EP}_{c}_check*.json'), key=lambda p: int(re.search(r'check(\d+)', p).group(1)))
    before[c] = json.load(open(cks[0], encoding='utf-8'))['verdict'] if cks else {}
    after[c] = json.load(open(cks[-1], encoding='utf-8'))['verdict'] if cks else {}
REDUB = {r['cid'] for r in rd(f'{F}/redub_zh_1226/清單.csv') if r['ep'] == EP}
out = []; changes = []; stat = collections.Counter(); blank_cells = []
for i, (s, f) in enumerate(zip(S, filled), 1):
    assert s['id'] == f['id'] and s['中文'] == f['zh'], s['id']
    row = dict(s)
    for c in COLS:
        old = f['old_' + c] if f['row_changed'] == '1' or (f['cell_changed'] == '1' and c.startswith('track_')) else f[c]
        new = final[c].get(i, '')
        if c.startswith('track_') and (f['cell_changed'] == '1' or f['cid'] in REDUB):
            new = ''; row[c] = ''; row[c + '_舊稿'] = f['old_' + c] or final[c].get(i, '')
            if c == 'track_en' and f['cid'] not in blank_cells: blank_cells.append(f['cid'])
            continue
        row[c] = new
        # 改動來源
        retrans = f['row_changed'] == '1' and c in ('en', 'sub_ja', 'sub_de', 'sub_es') and not re.search('沿用|外語不變', f['note'])
        if retrans:
            why = '中文有改，重譯（' + f['note'] + '）'
            if i in deai[c]: why += '；再經去 AI 腔：' + deai[c][i]['reason']
            changes.append(dict(語言=LANGN[c], id=s['id'], 舊=old, 新=new, 理由=why)); stat[c, '重譯'] += 1
            row[c + '_舊稿'] = old
        elif i in deai[c]:
            changes.append(dict(語言=LANGN[c], id=s['id'], 舊=deai[c][i]['old'], 新=new, 理由='去 AI 腔／潤稿：' + deai[c][i]['reason'])); stat[c, '去AI'] += 1
            row[c + '_舊稿'] = deai[c][i]['old']
        else:
            assert new == f[c], (s['id'], c)
    out.append(row)
# 檢查
for r in out:
    for c in ('en', 'track_en', 'track_ja', 'track_de'):
        if r[c] and r[c].count('(pause)') != r['中文'].count('（停）'): print('停不符', r['id'], c, r[c])
    for c in COLS:
        if '—' in r[c] or '–' in r[c]: print('破折號', r['id'], c)
import os
os.makedirs(OUTDIR, exist_ok=True)
with open(f'{OUTDIR}/{EP}_外語稿.csv', 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(S[0].keys())); w.writeheader(); w.writerows(out)
with open(f'{OUTDIR}/{EP}_改動清單.csv', 'w', encoding='utf-8-sig', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['語言', 'id', '舊', '新', '理由']); w.writeheader(); w.writerows(changes)
# 報告
today = datetime.date.today().isoformat()
L = [f'# {EP} 外語稿報告（{today}）', '',
     f'- 句數 {len(out)}，中文照送出檔一字不差。', f'- 中文有改的格 {len(blank_cells)} 格：track_en／track_ja／track_de 留空，等新預算再補（en 和三種字幕已填）。', '',
     '## 各欄改動數', '', '| 欄位 | 重譯（中文有改） | 去 AI 腔／潤稿 | 合計 |', '|---|---|---|---|']
for c in COLS:
    L.append(f'| {c}（{LANGN[c]}） | {stat[c, "重譯"]} | {stat[c, "去AI"]} | {stat[c, "重譯"] + stat[c, "去AI"]} |')
L += ['', f'合計 {len(changes)} 處，逐條見 `{EP}_改動清單.csv`（語言、id、舊、新、理由）。', '',
      '## 去 AI 腔檢查（改前 → 改後）', '']
for c in COLS:
    b = before[c]; a = after[c]
    L.append(f'- {c}：' + '；'.join(f'{k} {"PASS" if a.get(k) else "FAIL"}' + ('' if b.get(k) == a.get(k) else f'（改前 {"PASS" if b.get(k) else "FAIL"}）') for k in a))
L += ['', '## 拆句規則', '', '- 舊音軌稿一格一列，這次照中文句子拆開。拆開的句子用空格（日文不加）接回去，和舊稿一字不差（舊稿的換行當成空格）。',
      '- 字幕欄：同一句中文的幾條字幕用空格接成一行，分段照舊字幕。', '', '## 中文有改、音軌留空的格', '', '- ' + '、'.join(blank_cells)]
open(f'{OUTDIR}/{EP}_報告.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(EP, dict(stat), '改動', len(changes), '留空格', len(blank_cells))
