#!/usr/bin/env python3
"""交付一集：stickman 送出/EPx_旁白.csv → 套用測試版（run3）改法 → 核對 → 14 字規則（EP3～5）→ 登記 draft → 報告 → 收回/EPx_旁白.csv"""
import csv, glob, json, os, re, subprocess, sys, pathlib, datetime
EP = sys.argv[1]; NOTE = sys.argv[2] if len(sys.argv) > 2 else ''
T = os.path.expanduser('~/.claude/skills/narration-localization/tools')
PB = '/Volumes/Fish/personal/manga_localization/phrasebook'
R3 = '/private/tmp/claude-501/s/144943756547/scratchpad/deai/run3'
SM = '/Volumes/Fish/personal/fit_en_work/polish_v2'
D = pathlib.Path(f'/private/tmp/claude-501/s/144943756547/scratchpad/deai/deliver_{EP}'); D.mkdir(exist_ok=True); os.chdir(D)
DATE = datetime.date.today().strftime('%Y%m%d')
def run(*a): print('$', ' '.join(a)); subprocess.run(a, check=True)
run(sys.executable, f'{T}/stickman_csv.py', 'to-lines', f'{SM}/送出/{EP}_旁白.csv', '--ep', EP, '-o', f'{EP}_lines.csv')
subprocess.run([sys.executable, f'{T}/deai_check.py', 'check', f'{EP}_lines.csv', '--lang', 'zh', '--ep', EP, '--pb', PB, '-o', f'{EP}_check1.md', '--json', f'{EP}_check1.json'])
# 測試版改法（各輪 changes 合併，依 old 文字對應）
ch = {}
for p in sorted(glob.glob(f'{R3}/{EP}_changes*.csv')):
    for r in csv.DictReader(open(p, encoding='utf-8', newline='')):
        if r['old'] in ch: ch[r['old']]['new'] = r['new']; ch[r['old']]['reason'] += ('' if r['reason'] in ch[r['old']]['reason'] else '；' + r['reason'])
        else: ch[r['old']] = dict(r)
ch = {k: v for k, v in ch.items() if v['old'] != v['new']}
def nchars(t): return len(re.sub(r'[^\w]', '', t.replace('（停）', '')))
lines = list(csv.DictReader(open(f'{EP}_lines.csv', encoding='utf-8', newline='')))
out, applied, short_revert = [], 0, []
for r in lines:
    nr = dict(r); nr['reason'] = ''
    c = ch.get(r['text'])
    if c:
        if EP in ('EP3', 'EP4', 'EP5') and nchars(c['new']) < 14 and not (nchars(r['text']) < 14 and c['new'] == r['text']):
            short_revert.append((r['lid'], r['cid'], r['text'], c['new']))
        else:
            nr['text'] = c['new']; nr['reason'] = c['reason']; applied += 1
    out.append(nr)
with open(f'{EP}_edited.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['ep', 'cid', 'idx', 'lid', 'text', 'reason']); w.writeheader(); w.writerows(out)
sys.stdout.flush()
print(f'套用 {applied} 句（測試版 {len(ch)}）；14 字規則退回 {len(short_revert)}')
rej = f'{EP}_rejects.csv'
if os.path.exists(rej): os.replace(rej, rej + '.old')
run(sys.executable, f'{T}/deai_check.py', 'verify', f'{EP}_lines.csv', f'{EP}_edited.csv', '--lang', 'zh', '-o', f'{EP}_v1.csv', '--changes', f'{EP}_changes.csv', '--report', f'{EP}_check1.json', '--rejects', rej)
subprocess.run([sys.executable, f'{T}/deai_check.py', 'check', f'{EP}_v1.csv', '--lang', 'zh', '--ep', EP, '--pb', PB, '-o', f'{EP}_check2.md', '--json', f'{EP}_check2.json'])
run(sys.executable, f'{T}/deai_check.py', 'ingest', f'{EP}_v1.csv', '--lang', 'zh', '--ep', EP, '--pb', PB, '--draft')
fr = sorted(glob.glob(f'{R3}/{EP}_freply*.txt'))
rep = f'{PB}/report/{EP}_zh_{DATE}_delivery.md'
run(sys.executable, f'{T}/deai_check.py', 'report', '--ep', EP, '--lang', 'zh', '--before', f'{EP}_check1.json', '--after', f'{EP}_check2.json', '--changes', f'{EP}_changes.csv', '--fluency', *fr, '--rejects', rej, '-o', rep)
s = pathlib.Path(rep).read_text(encoding='utf-8'); h, body = s.split('\n', 1)
extra = ''.join(f'- 第 {lid} 行（{cid}）測試版的改句去掉標點不到 14 字，照說明.md 第 6 條退回原句。原：{o}｜改：{n}\n' for lid, cid, o, n in short_revert)
note = (f'\n**這份是交付版**（stickman 2026-12-25 正式送稿，輸入 `fit_en_work/polish_v2/送出/{EP}_旁白.csv`，交回 `polish_v2/收回/{EP}_旁白.csv`）。'
        f'行號是送來的 CSV 的列序，括號裡是 stickman 的 id（cid#idx）。改法沿用 12/25 測試版（原句一字不差），再用送來的稿重新核對：一句對一句、（停）數量位置不變、長度 ±15%、數字譯名不變、沒有破折號'
        + ('、EP3～EP5 每句去掉標點 ≥14 字' if EP in ('EP3', 'EP4', 'EP5') else '') + '。資料庫登記 draft，定稿後再改 finished。\n' + (NOTE + '\n' if NOTE else '') + (extra if extra else ''))
pathlib.Path(rep).write_text(h + '\n' + note + body, encoding='utf-8')
run(sys.executable, f'{T}/stickman_csv.py', 'from-lines', f'{SM}/送出/{EP}_旁白.csv', '--changes', f'{EP}_changes.csv', '-o', f'{SM}/收回/{EP}_旁白.csv')
a = list(csv.DictReader(open(f'{SM}/送出/{EP}_旁白.csv', encoding='utf-8-sig', newline=''))); b = list(csv.DictReader(open(f'{SM}/收回/{EP}_旁白.csv', encoding='utf-8-sig', newline='')))
assert len(a) == len(b) and all(x['id'] == y['id'] and x['原句'] == y['原句'] and x['格子'] == y['格子'] and x['ep'] == y['ep'] for x, y in zip(a, b))
chg = [y for y in b if y['改句']]
bad14 = [y['id'] for y in chg if EP in ('EP3', 'EP4', 'EP5') and nchars(y['改句']) < 14]
print(f'收回檔 OK：{len(b)} 列、改句 {len(chg)}、放行全空 {all(y["放行"] == "" for y in b)}、破折號 {sum("——" in y["改句"] for y in chg)}、14 字不足 {bad14}')
arch = pathlib.Path(f'/Volumes/Fish/personal/manga_localization/deai_test/deliveries/{EP}_zh_{DATE}'); arch.mkdir(parents=True, exist_ok=True)
for p in D.glob(f'{EP}_*'): (arch / p.name).write_bytes(p.read_bytes())
pathlib.Path(f'{PB}/changes/{EP}_zh_{DATE}_delivery.csv').write_bytes(pathlib.Path(f'{EP}_changes.csv').read_bytes())
print('report:', rep)
