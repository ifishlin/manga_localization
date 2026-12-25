"""從 out_EPx/EPx_改動清單.csv 產 Codex 審查 prompt（每集每語言一則）。用法：python3 codex_prompts.py 1"""
import csv, sys, os, collections
e = sys.argv[1]; EP = f'EP{e}'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))
ch = rd(f'out_{EP}/{EP}_改動清單.csv')
zh = {r['id']: r['中文'] for r in rd(f'out_{EP}/{EP}_外語稿.csv')}
G = {'en': ('正式英文配音稿', '國際版英文音軌'), 'ja': ('日文字幕', '國際版日文音軌'), 'de': ('德文字幕', '國際版德文音軌'), 'es': ('西文字幕',)}
LN = {'en': 'American English', 'ja': 'Japanese', 'de': 'German', 'es': 'Latin American Spanish (es-419)'}
os.makedirs(f'codex_{EP}', exist_ok=True)
for k, names in G.items():
    rows = [r for r in ch if r['語言'] in names]
    if not rows: continue
    body = []
    for r in rows:
        body.append(f"- [{r['語言']}] {r['id']}\n  zh: {zh[r['id']]}\n  OLD: {r['舊']}\n  NEW: {r['新']}")
    txt = f"""You are reviewing edited lines of a {LN[k]} localization of a Traditional-Chinese comic narration (second person "you"; the Doc = 博士). Each item gives the Chinese source (zh), the previous text (OLD) and the new text (NEW). Items tagged 配音稿/音軌 are TTS dub scripts (ElevenLabs; "(pause)" marks a pause and must stay); items tagged 字幕 are subtitle text (several cues joined by spaces).

Report PROBLEMS ONLY with NEW, one per line, format:
id | WRONG or LOSS or UNNATURAL or TTS | what is wrong | suggested fix (same length or shorter)

WRONG = meaning differs from zh; LOSS = something in zh is missing; UNNATURAL = not how a native speaker would say it; TTS = likely misread by TTS. Do not rewrite lines that are fine. Do not comment on OLD. Keep dinosaur names and the term "the Doc" as they are. End with a line "DONE n problems".

{chr(10).join(body)}
"""
    open(f'codex_{EP}/{k}_prompt.txt', 'w', encoding='utf-8').write(txt)
    print(EP, k, len(rows), '條', len(txt), '字')
