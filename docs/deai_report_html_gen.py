#!/usr/bin/env python3
"""把 phrasebook/report 的去 AI 腔 markdown 報告（總表＋每集）轉成一頁 HTML，原句／改句做字元級差異標色。
用法：python3 docs/deai_report_html_gen.py 20261225  → docs/deai_report_20261225.html
"""
import re, html, difflib, pathlib, sys
R = pathlib.Path('phrasebook/report'); DATE = sys.argv[1] if len(sys.argv) > 1 else '20261225'
CAT_COLOR = {'用字': '#b3261e', '頻率': '#1f5fbf', '節奏': '#7a4e00', '通順': '#2e7d32', '回放': '#6b6b6b'}

def diff_html(old, new):
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    o, n = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        a, b = html.escape(old[i1:i2]), html.escape(new[j1:j2])
        if op == 'equal': o.append(a); n.append(b)
        elif op == 'delete': o.append(f'<del>{a}</del>')
        elif op == 'insert': n.append(f'<ins>{b}</ins>')
        else: o.append(f'<del>{a}</del>'); n.append(f'<ins>{b}</ins>')
    return ''.join(o), ''.join(n)

def inline(s):
    s = html.escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'`(.+?)`', r'<code>\1</code>', s)
    return s

def md_to_html(text):
    out, i, lines = [], 0, text.splitlines()
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('# '):
            out.append(f'<h1>{inline(ln[2:])}</h1>')
        elif ln.startswith('## '):
            t = ln[3:]
            m = re.match(r'(\d+)\. (用字|頻率|節奏|通順|回放)（(\d+) 行）', t)
            if m:
                c = m.group(2)
                out.append(f'<h2><span class="cat" style="background:{CAT_COLOR[c]}">{c}</span> {m.group(3)} 行</h2>')
            else:
                out.append(f'<h2>{inline(re.sub(r"^\d+\. ", "", t))}</h2>')
        elif ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                if not re.match(r'^\|[-| ]+\|$', lines[i]):
                    rows.append([c.strip() for c in lines[i].strip('|').split('|')])
                i += 1
            out.append('<table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr></thead><tbody>')
            for r in rows[1:]:
                cls = ' class="total"' if r and r[0] in ('合計', '結果') else ''
                cells = []
                for c in r:
                    s = inline(c)
                    s = s.replace('PASS', '<span class="pass">PASS</span>').replace('FAIL', '<span class="fail">FAIL</span>')
                    if c in CAT_COLOR:
                        s = f'<span class="cat" style="background:{CAT_COLOR[c]}">{c}</span>'
                    cells.append(f'<td>{s}</td>')
                out.append(f'<tr{cls}>' + ''.join(cells) + '</tr>')
            out.append('</tbody></table>')
            continue
        elif re.match(r'^- \*\*\d+\*\*', ln):
            m = re.match(r'^- \*\*(\d+)\*\*（(.+?)）(.*)$', ln)
            lid, cid, reason = m.group(1), m.group(2), m.group(3)
            old = new = ''
            if i + 1 < len(lines) and lines[i + 1].startswith('  - 原：'):
                old = lines[i + 1][5:]; i += 1
            if i + 1 < len(lines) and lines[i + 1].startswith('  - 改：'):
                new = lines[i + 1][5:]; i += 1
            oh, nh = diff_html(old, new)
            out.append(f'<div class="chg"><div class="chg-h"><span class="lid">{lid}</span><span class="cid">{html.escape(cid)}</span><span class="why">{inline(reason)}</span></div>'
                       f'<div class="row"><span class="lab">原</span><span class="txt">{oh}</span></div><div class="row"><span class="lab">改</span><span class="txt">{nh}</span></div></div>')
        elif ln.startswith('- ') or ln.startswith('  - '):
            items = []
            while i < len(lines) and (lines[i].startswith('- ') or lines[i].startswith('  - ')):
                depth = 1 if lines[i].startswith('  ') else 0
                items.append((depth, lines[i].lstrip(' -')))
                i += 1
            out.append('<ul>')
            open_sub = False
            for depth, t in items:
                if depth == 1:
                    if not open_sub:
                        out.append('<ul>'); open_sub = True
                    out.append(f'<li>{inline(t)}</li>')
                else:
                    if open_sub:
                        out.append('</ul>'); open_sub = False
                    out.append(f'<li>{inline(t)}</li>')
            if open_sub:
                out.append('</ul>')
            out.append('</ul>')
            continue
        elif ln.strip():
            out.append(f'<p>{inline(ln)}</p>')
        i += 1
    return '\n'.join(out)

views = [('summary', '總表', (R / f'deai_zh_EP1-5_{DATE}_summary.md').read_text(encoding='utf-8'))]
for e in range(1, 6):
    views.append((f'ep{e}', f'EP{e}', (R / f'EP{e}_zh_{DATE}_v2.md').read_text(encoding='utf-8')))
nav = ''.join(f'<a href="#{k}" data-v="{k}">{t}</a>' for k, t, _ in views)
secs = ''.join(f'<section id="v-{k}" class="view">{md_to_html(md)}</section>' for k, t, md in views)
legend = ('改動的句子：<del>紅色刪除線</del>是拿掉的字，<ins>綠底</ins>是加上去的字。類別：'
          f'<span class="cat" style="background:{CAT_COLOR["用字"]}">用字</span> AI 句型／機器字，不管用幾次都改　'
          f'<span class="cat" style="background:{CAT_COLOR["頻率"]}">頻率</span> 說法沒錯但用太多或前兩集用過　'
          f'<span class="cat" style="background:{CAT_COLOR["節奏"]}">節奏</span>　'
          f'<span class="cat" style="background:{CAT_COLOR["通順"]}">通順</span> 純潤稿　'
          f'<span class="cat" style="background:{CAT_COLOR["回放"]}">回放</span> 跟著原行改的重播行')
CSS = """
:root{--ink:#1d1d1b;--mute:#6b6b6b;--line:#e4e1da;--bg:#faf9f6;--card:#fff}
*{box-sizing:border-box}body{margin:0;font-family:"Noto Sans TC","PingFang TC","Microsoft JhengHei",system-ui,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6}
header{position:sticky;top:0;background:#fff;border-bottom:1px solid var(--line);z-index:5}
.wrap{max-width:1000px;margin:0 auto;padding:0 20px}
header .wrap{display:flex;align-items:center;gap:6px;height:52px;overflow-x:auto}
header .t{font-weight:700;margin-right:12px;white-space:nowrap}
nav a{text-decoration:none;color:var(--mute);padding:6px 12px;border-radius:999px;white-space:nowrap}nav a.on{background:var(--ink);color:#fff}
main .wrap{padding:24px 20px 80px}.view{display:none}.view.on{display:block}
h1{font-size:22px;margin:0 0 16px}h2{font-size:17px;margin:32px 0 12px;padding-bottom:6px;border-bottom:1px solid var(--line)}
table{border-collapse:collapse;width:100%;background:var(--card);font-size:14px;margin:8px 0 16px}th,td{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}th{background:#f1efe9;font-weight:600}tr.total td{font-weight:700;background:#f7f6f2}
.pass{color:#2e7d32;font-weight:700}.fail{color:#b3261e;font-weight:700}
.cat{display:inline-block;color:#fff;font-size:12px;padding:1px 8px;border-radius:999px;vertical-align:middle}
.chg{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:10px 0}
.chg-h{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;font-size:13px;color:var(--mute);margin-bottom:6px}.lid{font-weight:700;color:var(--ink);font-size:15px}.cid{font-family:ui-monospace,Menlo,monospace;font-size:12px}
.row{display:flex;gap:10px;margin:3px 0}.lab{flex:0 0 1.4em;color:var(--mute);font-size:13px;padding-top:2px}.txt{flex:1}
del{background:#fde2e0;color:#8b1a12;text-decoration:line-through}ins{background:#dcf2dd;color:#1b5e20;text-decoration:none}
ul{padding-left:22px}li{margin:3px 0}code{background:#f1efe9;padding:0 4px;border-radius:4px;font-size:13px}
.legend{font-size:13px;color:var(--mute);margin:0 0 12px}
"""
JS = """
const views=[...document.querySelectorAll('.view')],links=[...document.querySelectorAll('nav a')];
function show(){let k=location.hash.replace('#','');if(!document.getElementById('v-'+k))k='summary';
views.forEach(v=>v.classList.toggle('on',v.id==='v-'+k));links.forEach(a=>a.classList.toggle('on',a.dataset.v===k));window.scrollTo(0,0);}
addEventListener('hashchange',show);show();
"""
page = f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>EP1～EP5 中文旁白去 AI 腔報告</title>
<meta name="claude:search" content="科普動畫中文旁白五集的去 AI 腔報告。有一張總表和五個分頁，每一集列出改前改後的數字、改了幾句、為什麼改（用字、頻率、節奏、通順、回放五類），每一句改動都顯示原句和改句，差異處標紅刪、綠加。也列出資料庫跨集擋到的說法和要人決定的事。像一份編輯校對報告。">
<style>{CSS}</style></head><body>
<header><div class="wrap"><span class="t">去 AI 腔報告 {DATE[:4]}-{DATE[4:6]}-{DATE[6:]}</span><nav>{nav}</nav></div></header>
<main><div class="wrap"><p class="legend">{legend}</p>
{secs}</div></main>
<script>{JS}</script></body></html>'''
out = pathlib.Path(f'docs/deai_report_{DATE}.html'); out.write_text(page, encoding='utf-8'); print(out, len(page))
