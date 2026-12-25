#!/usr/bin/env python3
"""產生在地化流程圖 HTML（inline SVG）。"""
import html, pathlib

W = 1180
BOX_W, BOX_H, GAP, LEFT = 192, 58, 24, 44
PHASE_PAD_TOP, ROW_H, PHASE_GAP = 46, 96, 26

# kind: me=我（翻譯端） sm=製作端 stickman  ag=子代理  cx=Codex  us=使用者決定  tool=程式
PHASES = [
 dict(title="1. 輸入", who="製作端給",
      rows=[[("sm","中文旁白\ndialogue_zh.csv"),("sm","圖片＋分鏡\nimages / storyboard"),("tool","prepare_episode.py\n建 manifest、分批"),("me","素材檢查\n格數、（停）、疑點")]],
      labels=["每集", "", "→ batches/"],
      note="原文、圖片、分鏡一律不改；原文疑點只回報。"),
 dict(title="2. 英文配音稿", who="我＋子代理",
      rows=[[("ag","翻譯子代理\n分批、看圖、PBP-VIS-NUM"),("ag","獨立審查子代理\n逐行 PASS／REVISE"),("tool","merge_reviews\nassemble_outputs"),("tool","validate\n--ratio 0"),("ag","母語語感檢查\nnative_pass.py")],
            [("tool","cell_map.py\n行↔格對應、跨格切點"),("me","narration_en.csv\nnarration_en.txt（TTS 用）")]],
      labels=["結果 json", "REVISE 回修", "", "0 錯", "findings 定案", "", ""],
      note="固定譯名：博士＝the Doc、回家按鈕＝the home button；英文長度不受畫面限制（畫面跟英文音長走）。"),
 dict(title="3. 字幕 ja-JP／de-DE／es-419", who="三語平行，各一組子代理",
      rows=[[("tool","build_subtitle_master\n（從中文，不從英文）"),("ag","翻譯子代理 ×3\n一語言一人、分段"),("ag","審查子代理 ×3\n忠實、Netflix 規則"),("tool","validate_subtitles\n行長、CPS、每語規則"),("ag","母語語感檢查\n每語言")],
            [("tool","assemble_subtitles\n時間軸 PENDING → 只出文字稿"),("sm","製作端回 render\n配好的英文影片"),("tool","timing_from_render.py\n格長＋Whisper 切點"),("me","SRT／VTT\n各語言")]],
      labels=["drafts", "stale 回修", "", "0 錯", "", "", "等", "timing VERIFIED"],
      note="字幕只為「英文配音版影片」做，所以時間軸一定要等製作端的英文 render；中文改了才重翻，英文換說法不重翻。"),
 dict(title="4. 關卡與交付", who="唯一的出口",
      rows=[[("tool","gate.py\nG1–G13 全部要過"),("tool","deliver.py\n唯一能寫交付資料夾的程式"),("sm","stickman 的交付資料夾\n＋ README、DELIVERY.md"),("tool","revision.py snapshot\n拍快照 v1、v2…")]],
      labels=["沒過就停", "hook 擋其他寫入", "交付後"],
      note="PreToolUse hook guard_delivery.py：任何不經 deliver.py 的寫入都被擋。fit_en_work 不是交付資料夾，可直接寫。"),
 dict(title="5. 製作端（stickman／voice_training）", who="我不碰",
      rows=[[("sm","ElevenLabs 配音\n一格一個音檔"),("sm","剪片、render"),("sm","回譯檢查、Whisper\n量速度"),("sm","回報格號\nLOSS／超速／念錯")]],
      labels=["扣點數，先問使用者", "", "", "→ 我只改那幾格"],
      note="TTS 要花點數，由製作端問使用者同意；時間軸、音檔、成片都由製作端產生。"),
 dict(title="6. 「中文長度」配音稿（fit125 英文、dub_ja 日文、dub_de 德文）", who="稿子遷就畫面",
      rows=[[("sm","budget.csv\n每格秒數 → 字數預算"),("me","從中文寫稿\n每格 ≤ 90% 預算"),("tool","檢查腳本\n格數、(pause)、預算"),("ag","母語審稿子代理\n讀音、歧義、文法"),("cx","Codex 定稿審查\n整份送，分四類回報")],
            [("me","script.csv\n交 fit_en_work/EPx_xx/"),("sm","配音＋回譯＋量速"),("sm","回報格號"),("me","只改指定格\n寫回、回一句"),("sm","重配那幾格")]],
      labels=["", "problems 0", "採讀音歧義類", "必做", "", "", "", "", ""],
      note="讀音與用詞問題由我定案，不問使用者、不留試聽（使用者 12/23 定）。拿不準 → 送 Codex 一則小請求再定案。日文讀音政策、德文 TTS 寫法在 DUB_FIT_SCRIPTS.md。"),
 dict(title="7. 改版（localization-revisions）", who="交付後中文或英文改了",
      rows=[[("sm","中文改了\ndialogue_zh.csv"),("tool","prepare --force\nrevision.py diff"),("us","差異報告給使用者\n伏筆要不要一起改"),("tool","revision.py carry\n沒改的搬走、改的標 stale"),("ag","只重翻受影響的\n行與 cue → 重審")],
            [("tool","gate → deliver\n→ snapshot vN+1"),("sm","只重配受影響的格")]],
      labels=["", "diff_vN.md", "同意後", "", "", "", ""],
      note="只重做受影響的行，不整集重翻、不整集重配。英文換說法 → 字幕不重翻，只重算時間。"),
 dict(title="8. 版控", who="每次交付、每次改 skill",
      rows=[[("tool","manga_localization\n工作區、交付、Codex 紀錄"),("tool","localization-skills repo\n兩個 skill：流程正本"),("sm","stickman_pipeline\n製作端的 repo，我不 commit")]],
      labels=["", ""],
      note="images、音檔、本機設定不進版控；fit_en_work 的文字檔鏡像到 localization_output/dub_xx/fit_en_work_snapshot/。"),
]

FILL = {"me":"var(--me)", "sm":"var(--sm)", "ag":"var(--ag)", "cx":"var(--cx)", "us":"var(--us)", "tool":"var(--tool)"}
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
legend_y = y
svg.append(f'<text x="{LEFT}" y="{y+14}" font-size="12.5" font-weight="600">圖例</text>')
lx = LEFT + 50
for k, lab in [("me","我（翻譯端）"),("ag","子代理"),("tool","程式／檢查"),("cx","Codex"),("sm","製作端 stickman"),("us","使用者決定")]:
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
                    # 換行：從上一列最後一格底部繞到這一列第一格左側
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
<title>旁白在地化流程圖</title>
<meta name="claude:search" content="漫畫動畫旁白在地化的流程圖：從中文旁白到英文配音稿、三語字幕、關卡與交付、製作端配音、中文長度配音稿、改版、版控，八個階段的方塊與箭頭圖。一張可捲動的 SVG 流程圖，附圖例與每段的規則說明。也叫 pipeline flowchart、工作流程圖。">
<style>
  :root {{ color-scheme: light dark;
    --me:#dbeafe; --sm:#f3f4f6; --ag:#fef3c7; --cx:#fce7f3; --us:#dcfce7; --tool:#ffffff; }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --me:#1e3a5f; --sm:#2a2a2e; --ag:#4a3a10; --cx:#4a1d36; --us:#14401f; --tool:#1b1b1f; }}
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
<h1>旁白在地化流程圖</h1>
<p class="lead">一集從中文旁白進來，到英文配音、三語字幕、中文長度的外語配音稿出去，中間每一步誰做、用什麼程式、過什麼關卡。虛線框是製作端（stickman）的工作，我不碰；其餘是我和子代理。</p>
<figure>
<svg viewBox="0 0 {W} {H}" role="img" aria-label="旁白在地化八個階段的流程：輸入、英文配音稿、字幕、關卡與交付、製作端、中文長度配音稿、改版、版控" fill="currentColor" stroke-width="1.2">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
    <path d="M0,0 L10,5 L0,10 z" fill="currentColor" stroke="none"/>
  </marker>
</defs>
{svg_body}
</svg>
<figcaption>每一段由左到右、換列繼續；箭頭上的字是傳遞的東西或進入下一步的條件。第 2、3 段在一集裡是平行做的；第 6 段是另一條獨立的流程，用於中文版影片加外語配音軌。</figcaption>
</figure>

<table>
<tr><th>分工</th><th>內容</th></tr>
<tr><td>我（翻譯端）</td><td>中文 → 英文配音稿；中文 → 各語字幕；拿到時間軸後產生 SRT／VTT；「中文長度」的英文、日文、德文配音稿；所有讀音與用詞問題由我定案。</td></tr>
<tr><td>子代理</td><td>翻譯、獨立審查、母語語感檢查，各自獨立，不看彼此的結論。</td></tr>
<tr><td>Codex</td><td>疑慮時送一則小請求；每份定稿交付前整份送審一次（使用者 12/23 定）。一次一份，每次記 codex_requests.log。</td></tr>
<tr><td>製作端 stickman</td><td>ElevenLabs 配音（扣點數前先問使用者）、剪片、render、回譯、Whisper 量速度；只回「格號」，我只改那幾格。</td></tr>
<tr><td>使用者</td><td>決定：要哪些語言、改版的影響範圍要不要一起改、要不要花點數重配。不需要判斷任何語言問題。</td></tr>
</table>

<table>
<tr><th>關卡</th><th>擋什麼</th></tr>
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
