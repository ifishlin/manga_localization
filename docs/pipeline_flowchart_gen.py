#!/usr/bin/env python3
"""產生在地化流程圖 HTML（inline SVG）。v2：三個任務＋去 AI 腔迴圈（2026-12-25）。"""
import html, pathlib

W = 1180
BOX_W, BOX_H, GAP, LEFT = 192, 58, 24, 44
PHASE_PAD_TOP, ROW_H, PHASE_GAP = 46, 96, 26

# kind: me=我（翻譯端） sm=製作端 stickman  ag=子代理  cx=Codex  us=使用者決定  tool=程式  db=資料庫
PHASES = [
 dict(title="0. 總覽：三個任務的先後", who="順序固定",
      rows=[[("sm","stickman 送中文稿\nstoryboard.json 或 CSV"),("me","任務一：中文潤稿\n去 AI 腔＋念得順"),("sm","stickman 套回 studio\n要不要先給使用者看，他問"),("me","任務二：英文版影片\n英文配音稿＋西日德"),("me","任務三：國際版影片\n國際英文稿＋日德配音稿")],
            [("us","使用者改了中文稿"),("me","重走任務一\n只有改到的格會動"),("tool","localization-revisions\n二、三只重做受影響的行")]],
      labels=["每集", "整份稿＋改動清單", "潤過的中文稿", "同一份中文稿", "", "", "diff"],
      note="任務二、三的輸入永遠是任務一的產出。每一種語言翻完都要去 AI 腔＋潤稿，不是超標才做。做稿順序不限集數（EP4 先做也行）。"),
 dict(title="1. 任務一：中文潤稿（去 AI 腔＋潤稿）", who="我＋一個編輯子代理，整集一次",
      rows=[[("tool","deai_check extract\nstoryboard → lines.csv"),("tool","deai_check check\n黑名單、重複、跨集、節奏"),("tool","deai_check prompt\n黑名單＋前兩集用過＋報告"),("ag","編輯子代理\n六種改法，只列改的行"),("tool","deai_check parse\n回覆 → edited.csv")],
            [("tool","deai_check verify\n行、（停）、±15%、數字"),("tool","check 再跑\n殘留 → 第二輪（最多兩輪）"),("tool","deai_check ingest\n這集登記進 history"),("me","還 stickman：整份稿\n＋ changes CSV ＋ 報告"),("sm","stickman 套進 studio\ncli.py；我不寫 studio")]],
      labels=["只取 active 格", "report.md／json", "prompt.txt", "行號｜改後全文", "", "不合的退回原句", "PASS", "draft 或 finished", "", ""],
      note="不動：事實、數字、笑點、行數、（停）數量位置、畫面上畫出來的東西。回放行（和前面一字不差）跟原行一起改。EP3、EP5 劇情鎖定：只列清單，使用者在 stickman 那邊說可以才套。"),
 dict(title="2. 去 AI 腔資料庫（phrasebook/）", who="規則寫死在 DEAI_STANDARD.md，不靠哪個 session 的判斷",
      rows=[[("db","tics.json 黑名單\ntier 0／2／3、quota、證據"),("db","history.jsonl 流水帳\n每集每語言：命中、重複片段、比喻"),("tool","候選審查 prompt 09\n最近 5 集 ≥3 集或單集 ≥3 次"),("us","中文黑名單\n使用者意見優先"),("tool","check 用它們\n後做的避開先做的")],
            [("db","tier 0：永遠不用"),("db","tier 2：一集 quota 次\n下一集可再用"),("db","tier 3：最近做完的兩集\n用過就避開，過兩集可再用"),("db","草稿也 ingest\n標 draft，只提醒不算超標")]],
      labels=["", "程式抓，不經人判斷", "YES → 進黑名單", "", "", "", "", ""],
      note="用過不等於禁用：只有 tier 0 永遠不用。「最近做完的兩集」依做完先後算，不是集數。做完的那一集不回頭改。"),
 dict(title="3. 任務二：英文版影片（英文配音稿＋西日德）", who="不受時間限制，正常翻",
      rows=[[("me","潤過的中文稿\nprepare_episode.py"),("ag","翻譯子代理\n分批、看圖、PBP-VIS-NUM"),("ag","獨立審查子代理\n逐行 PASS／REVISE"),("tool","validate --ratio 0\ncell_map.py"),("ag","去 AI 腔編輯 pass\ndeai_check + prompt 10")],
            [("ag","母語語感檢查\nnative_pass.py"),("cx","Codex 定稿審查\n整份送"),("tool","gate → deliver\nnarration_en.csv／txt"),("ag","西／日／德 ×3\n從中文翻、各自去 AI 腔"),("tool","validate_subtitles\n→ 等英文 render 出 SRT／VTT")]],
      labels=["", "結果 json", "REVISE 回修", "0 錯", "history ingest", "", "findings 定案", "必做", "", "stale 回修", "timing VERIFIED"],
      note="西日德是字幕還是配音稿，待使用者確認；目前照字幕做。英文長度不受畫面限制（畫面跟英文音長走）。"),
 dict(title="4. 任務三：國際版影片（國際英文稿＋日德配音稿，中文長度）", who="稿子遷就畫面，每格 ≤ 預算 90%",
      rows=[[("sm","budget.csv\n每格秒數 → 字數預算"),("me","從潤過的中文寫稿\n英文、日文、德文"),("tool","檢查腳本\n格數、(pause)、預算"),("ag","去 AI 腔編輯 pass\n每一語言"),("ag","母語審稿子代理\n讀音、歧義、文法")],
            [("cx","Codex 定稿審查\n整份送，分四類回報"),("me","script.csv\n交 fit_en_work/EPx_xx/"),("sm","配音＋回譯＋量速"),("sm","回報超速格號"),("me","只縮那幾格\n寫回、回一句")]],
      labels=["", "problems 0", "history ingest", "採讀音歧義類", "", "必做", "", "", "→ 重配那幾格", ""],
      note="讀音與用詞問題由我定案，不問使用者。日文 5.5 字/秒、德文 14 字元/秒。Codex 建議超預算的要自己壓回 90%。"),
 dict(title="5. 製作端（stickman／voice_training）", who="我不碰",
      rows=[[("sm","ElevenLabs 配音\n一格一個音檔"),("sm","剪片、render"),("sm","回譯檢查、Whisper\n量速度"),("sm","回報格號\nLOSS／超速／念錯")]],
      labels=["扣點數，先問使用者", "", "", "→ 我只改那幾格"],
      note="TTS 要花點數，由製作端問使用者同意；時間軸、音檔、成片都由製作端產生。"),
 dict(title="6. 改版（localization-revisions）", who="交付後中文或英文改了",
      rows=[[("us","中文改了"),("me","重走任務一"),("tool","revision.py diff\n差異報告"),("us","伏筆要不要一起改"),("tool","revision.py carry\n沒改的搬走、改的標 stale")],
            [("ag","只重翻受影響的行與 cue\n→ 重審、去 AI 腔"),("tool","gate → deliver\n→ snapshot vN+1"),("sm","只重配受影響的格")]],
      labels=["", "", "diff_vN.md", "同意後", "", "", ""],
      note="只重做受影響的行，不整集重翻、不整集重配。英文換說法 → 字幕不重翻，只重算時間。"),
 dict(title="7. 關卡與版控", who="每次交付、每次改規則",
      rows=[[("tool","gate.py G1–G13\n沒過就停"),("tool","deliver.py\n唯一能寫交付資料夾"),("tool","guard_delivery.py hook\n擋其他寫入"),("cx","Codex\n每份定稿必經"),("tool","git：manga_localization\n＋ claude-localization-skills")]],
      labels=["", "", "", "", ""],
      note="phrasebook/（黑名單、流水帳、changes、report）進 manga_localization repo；規則文件與工具在 skills repo。stickman_pipeline 是製作端的 repo，我不 commit。"),
]

FILL = {"me":"var(--me)", "sm":"var(--sm)", "ag":"var(--ag)", "cx":"var(--cx)", "us":"var(--us)", "tool":"var(--tool)", "db":"var(--db)"}
DASH = {"sm":' stroke-dasharray="6 4"'}

def est(ln, size):
    return sum((size if ord(c) > 0x2E80 else size*0.56) for c in ln)
WARN = []
def text_lines(x, y, s, size=12.5, anchor="middle", bold_first=True):
    lines = s.split("\n")
    out = []
    n = len(lines); start = y - (n-1)*8
    for i, ln in enumerate(lines):
        if est(ln, size if i == 0 else size-1.5) > BOX_W-10: WARN.append(ln)
        w =' font-weight="600"' if (i == 0 and bold_first) else ''
        sz = size if i == 0 else size - 1.5
        out.append(f'<text x="{x}" y="{start + i*16}" text-anchor="{anchor}" font-size="{sz}"{w}>{html.escape(ln)}</text>')
    return "\n".join(out)

svg = []
y = 20
svg.append(f'<text x="{LEFT}" y="{y+14}" font-size="12.5" font-weight="600">圖例</text>')
lx = LEFT + 50
for k, lab in [("me","我（翻譯端）"),("ag","子代理"),("tool","程式／檢查"),("db","資料庫"),("cx","Codex"),("sm","製作端 stickman"),("us","使用者決定")]:
    svg.append(f'<rect x="{lx}" y="{y+2}" width="18" height="16" rx="3" fill="{FILL[k]}" stroke="currentColor"{DASH.get(k,"")}/>')
    svg.append(f'<text x="{lx+24}" y="{y+14}" font-size="12">{lab}</text>')
    lx += 26 + len(lab)*13 + 20
y += 40

for ph in PHASES:
    ph_top = y
    nrows = len(ph["rows"])
    ph_h = PHASE_PAD_TOP + nrows*ROW_H + 34
    svg.append(f'<rect x="20" y="{ph_top}" width="{W-40}" height="{ph_h}" rx="10" fill="none" stroke="currentColor" opacity="0.35"/>')
    svg.append(f'<text x="34" y="{ph_top+24}" font-size="15" font-weight="700">{html.escape(ph["title"])}</text>')
    svg.append(f'<text x="{W-34}" y="{ph_top+24}" font-size="12" text-anchor="end" opacity="0.75">{html.escape(ph["who"])}</text>')
    labels = ph["labels"]; li = 0
    prev_box = None
    for r, row in enumerate(ph["rows"]):
        by = ph_top + PHASE_PAD_TOP + r*ROW_H
        for i, (kind, txt) in enumerate(row):
            bx = LEFT + i*(BOX_W+GAP)
            svg.append(f'<rect x="{bx}" y="{by}" width="{BOX_W}" height="{BOX_H}" rx="6" fill="{FILL[kind]}" stroke="currentColor"{DASH.get(kind,"")}/>')
            svg.append(text_lines(bx+BOX_W/2, by+BOX_H/2+4, txt))
            if prev_box is not None:
                pbx, pby, same_row = prev_box
                lab = labels[li] if li < len(labels) else ""; li += 1
                if same_row == r:
                    x1, x2 = pbx+BOX_W, bx; ym = by+BOX_H/2
                    svg.append(f'<line x1="{x1+1}" y1="{ym}" x2="{x2-7}" y2="{ym}" stroke="currentColor" marker-end="url(#arrow)"/>')
                    if lab:
                        svg.append(f'<text x="{(x1+x2)/2}" y="{ym-7}" text-anchor="middle" font-size="10.5" opacity="0.8">{html.escape(lab)}</text>')
                else:
                    x1 = pbx+BOX_W/2; y1 = pby+BOX_H
                    ymid = by - (ROW_H-BOX_H)/2
                    x2 = bx - 14
                    svg.append(f'<path d="M{x1},{y1+1} V{ymid} H{x2} V{by+BOX_H/2} H{bx-7}" fill="none" stroke="currentColor" marker-end="url(#arrow)"/>')
                    if lab:
                        svg.append(f'<text x="{(x1+x2)/2}" y="{ymid-5}" text-anchor="middle" font-size="10.5" opacity="0.8">{html.escape(lab)}</text>')
            prev_box = (bx, by, r)
    note_y = ph_top + PHASE_PAD_TOP + nrows*ROW_H - (ROW_H-BOX_H) + 22
    svg.append(f'<text x="{LEFT}" y="{note_y}" font-size="11.5" opacity="0.85">{html.escape(ph["note"])}</text>')
    y = ph_top + ph_h + PHASE_GAP

H = y + 10
svg_body = "\n".join(svg)

page = f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>旁白在地化流程圖（三任務＋去 AI 腔）</title>
<meta name="claude:search" content="漫畫動畫旁白在地化的流程圖 v2：三個任務（中文潤稿、英文版影片、國際版影片）、去 AI 腔迴圈（deai_check、黑名單 tics.json、流水帳 history.jsonl、tier 0/2/3）、製作端、改版、關卡與版控。一張可捲動的 SVG 流程圖，附圖例、分工表、關卡表。也叫 pipeline flowchart、工作流程圖。">
<style>
  :root {{ color-scheme: light dark;
    --me:#dbeafe; --sm:#f3f4f6; --ag:#fef3c7; --cx:#fce7f3; --us:#dcfce7; --tool:#ffffff; --db:#ede9fe; }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --me:#1e3a5f; --sm:#2a2a2e; --ag:#4a3a10; --cx:#4a1d36; --us:#14401f; --tool:#1b1b1f; --db:#2e2650; }}
  }}
  body {{ margin:0; padding:24px; font-family: -apple-system, "PingFang TC", "Noto Sans TC", system-ui, sans-serif; line-height:1.5; }}
  main {{ max-width: 1200px; margin: 0 auto; }}
  h1 {{ font-size: 22px; margin: 0 0 6px; }}
  p.lead {{ margin: 0 0 18px; opacity: .85; font-size: 14px; }}
  figure {{ margin: 0; overflow-x: auto; }}
  svg {{ width: 100%; max-width: {W}px; height: auto; display:block; font-family: inherit; }}
  figcaption {{ font-size: 13px; opacity: .8; margin-top: 10px; }}
  table {{ border-collapse: collapse; font-size: 13.5px; margin-top: 20px; }}
  td, th {{ border: 1px solid color-mix(in srgb, currentColor 30%, transparent); padding: 6px 10px; text-align: left; vertical-align: top; }}
  th {{ font-weight: 600; }}
</style>
</head>
<body>
<main>
<h1>旁白在地化流程圖（三任務＋去 AI 腔）</h1>
<p class="lead">stickman 送一份中文稿進來，先走任務一（去 AI 腔＋潤稿）還回去；潤過的稿再分兩路：任務二做英文版影片（英文配音稿＋西日德），任務三做國際版影片（中文長度的英文、日文、德文配音稿）。每一種語言翻完都再過一次去 AI 腔。虛線框是製作端的工作，我不碰。</p>
<figure>
<svg viewBox="0 0 {W} {H}" role="img" aria-label="旁白在地化流程：總覽、任務一中文潤稿、去 AI 腔資料庫、任務二英文版、任務三國際版、製作端、改版、關卡與版控" fill="currentColor" stroke-width="1.2">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="currentColor" stroke="none"/>
  </marker>
</defs>
{svg_body}
</svg>
<figcaption>每一段由左到右、換列繼續；箭頭上的字是傳遞的東西或進入下一步的條件。第 1 段的「check → 編輯 → verify → check」是一個迴圈，最多兩輪；第 3、4 段裡的「去 AI 腔編輯 pass」就是同一個迴圈套在外語上。</figcaption>
</figure>

<table>
<tr><th>任務</th><th>收到</th><th>做</th><th>交回</th></tr>
<tr><td>一：中文潤稿</td><td>stickman 送來的中文稿（storyboard.json 或 CSV）</td><td>去 AI 腔＋潤稿到念得順；不動事實、數字、笑點、行數、（停）、畫面</td><td>整份中文稿（原格式、同格數）＋ changes CSV（ep、cid、原句、改句、理由）＋ deai 報告</td></tr>
<tr><td>二：英文版影片</td><td>任務一的中文稿</td><td>英文配音稿、西／日／德（不受時間限制）；每種語言去 AI 腔＋潤稿；母語審稿、Codex</td><td>四份稿；拿到英文配音時間軸後出 SRT／VTT</td></tr>
<tr><td>三：國際版影片</td><td>任務一的中文稿＋每格秒數 budget.csv</td><td>國際英文稿、日文、德文配音稿，每格 ≤ 預算 90%；去 AI 腔；母語審稿；Codex</td><td>三份 script.csv；配音後回報超速格號，只縮那幾格</td></tr>
</table>

<table>
<tr><th>去 AI 腔四類</th><th>意思</th><th>怎麼處理</th></tr>
<tr><td>A 口頭禪</td><td>轉場、預告、收尾、解釋標籤（就在這時、其實啊、也就是說、就這樣…了）</td><td>tier 2：一集 quota 次，多的刪掉，不換另一個口頭禪</td></tr>
<tr><td>B 招牌說法</td><td>誇張形容、比喻、招牌句（得不得了、一清二楚、像排練過）</td><td>tier 2 或 3：第二次起換平常講法；tier 3 最近做完的兩集用過就避開</td></tr>
<tr><td>C 節奏模板</td><td>（停）後接十字內俏皮收尾、句首連接詞、三連對稱</td><td>比例門檻：短收尾 ≤60%、句首連接詞 ≤10%、三連 ≤1</td></tr>
<tr><td>D 純機器字</td><td>真人不會講的字（翻譯成人話；英文 delve、crucial…）</td><td>tier 0：永遠不用，要兩個獨立來源才進名單</td></tr>
</table>

<table>
<tr><th>分工</th><th>內容</th></tr>
<tr><td>我（翻譯端）</td><td>任務一、二、三；所有讀音與用詞問題由我定案；黑名單的證據與候選審查；每次交付、改規則提交推送。</td></tr>
<tr><td>子代理</td><td>編輯 pass（整集一次，附黑名單與前兩集清單）、翻譯、獨立審查、母語語感檢查，各自獨立。</td></tr>
<tr><td>Codex</td><td>疑慮時送一則小請求；每份定稿交付前整份送審一次。一次一份，每次記 codex_requests.log。</td></tr>
<tr><td>製作端 stickman</td><td>套中文改稿（studio/cli.py）、ElevenLabs 配音（扣點數前先問使用者）、剪片、render、回譯、Whisper 量速度；只回「格號」。</td></tr>
<tr><td>使用者</td><td>中文黑名單的意見優先；決定要哪些語言、改版的影響範圍、要不要花點數重配、EP3／EP5 鎖定的稿能不能套。不需要判斷外語問題。</td></tr>
</table>

<table>
<tr><th>關卡</th><th>擋什麼</th></tr>
<tr><td>deai_check check</td><td>黑名單命中 >10／超 quota、集內重複片段 ≥3 次、tier 3 跨集重複、（停）短收尾 >60%、句首連接詞 >10%。</td></tr>
<tr><td>deai_check verify</td><td>編輯子代理改壞的行：行號不存在、（停）數量或位置變了、長度超 ±15%、數字變了 → 退回原句。</td></tr>
<tr><td>validate --ratio 0</td><td>行數、ID、順序、數字、（停）位置和英文稿不一致。</td></tr>
<tr><td>validate_subtitles</td><td>每語言的行長、每秒字數、cue 數、stale 未處理。</td></tr>
<tr><td>gate.py G1–G13</td><td>有行沒審、母語檢查沒定案、分鏡中文和我們的不一致、時間軸未驗證等；沒過就不能交付。</td></tr>
<tr><td>guard_delivery.py hook</td><td>任何不經 deliver.py 寫進交付資料夾的動作。</td></tr>
<tr><td>檢查腳本（配音稿）</td><td>格數對應、(pause) 數量、每格超過預算 90%、敬稱／縮寫。</td></tr>
</table>
</main>
</body>
</html>
'''
out = pathlib.Path('/Volumes/Fish/personal/manga_localization/docs/pipeline_flowchart.html')
out.write_text(page, encoding='utf-8')
print('wrote', out, 'H=', H)
for w in WARN: print('TOO WIDE:', w)
