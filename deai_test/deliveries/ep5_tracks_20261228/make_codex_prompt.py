import sys,csv,importlib.util
lang,draft,out=sys.argv[1],sys.argv[2],sys.argv[3]
rows=list(csv.DictReader(open('送出.csv',encoding='utf-8-sig')))
spec=importlib.util.spec_from_file_location('d',draft); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cap={'en':'en字元上限','ja':'ja字數上限','de':'de字元上限'}[lang]
H={'de':"""You are reviewing a German TTS dub script (ElevenLabs, voice reads German) of a Traditional-Chinese comic narration, episode 5 (Pompeji, AD 79). Second person "du" = der Doc (a grumpy, stingy professor); "dein Assistent" = his part-time student helper (computer science, overstayed his degree). Neither character has spoken lines; everything is narration. The audio must fit the Chinese video timing, so each line is deliberately condensed; each item shows the character limit, and a fix must not exceed it. "(pause)" marks a pause and must stay where it is.

Script conventions (do not flag these): informal du throughout, never Sie; all numbers and years spelled out in words (neunzehnhundertvierundvierzig); no hyphens anywhere, compounds written solid or as separate words; no German quotation marks; "ppm" written as "p p m"; kilometers kept as Kilometer. Fixed spellings: Pompeji, Vesuv, Nuceria, das Nuceria Tor, Misenum, Herculaneum, Stabiae, Neapel, Pozzuoli, Capri, Kampanien, Plinius der Ältere / der Jüngere, Loki, National Geographic. Hedges in the Chinese (etwa, wohl, Forscher streiten, manche Studien) must stay hedged.

Report PROBLEMS ONLY, one per line, format:
id | WRONG or LOSS or UNNATURAL or TTS | what is wrong | suggested fix (within the limit, same or shorter)

WRONG = meaning differs from zh; LOSS = information, joke or callback in zh is missing; UNNATURAL = not how a native German speaker would say it, wrong grammar or case, or reads like machine text; TTS = likely misread by ElevenLabs. Do not rewrite lines that are fine. End with a line "DONE n problems".
""",
'ja':"""You are reviewing a Japanese TTS dub script (ElevenLabs, voice reads Japanese) of a Traditional-Chinese comic narration, episode 5 (ポンペイ, AD 79). Second person 君 = はかせ (a grumpy, stingy professor; written in kana as はかせ on purpose); 助手 = his part-time student helper (computer science, overstayed his degree). Neither character has spoken lines; everything is narration in a storyteller's plain style (常体). The audio must fit the Chinese video timing, so each line is deliberately condensed; each item shows the character limit (counted in characters, excluding "(pause)"), and a fix must not exceed it. "(pause)" marks a pause and must stay where it is.

Script conventions (do not flag these): はかせ in kana; 三日 read みっか, 二人 read ふたり; numbers in Arabic digits are fine; no 、 directly between two numbers; 火口 means かこう. Fixed spellings: ポンペイ, ベスビオ, ヌケリア, ヌケリア門, ミセヌム, ヘルクラネウム, スタビアエ, ナポリ, ポッツオーリ, カプリ, カンパニア, 大プリニウス / 小プリニウス, ロキ, ナショナルジオグラフィック. Hedges in the Chinese (約, たぶん, 学者はまだ議論中, 一部の研究) must stay hedged.

Report PROBLEMS ONLY, one per line, format:
id | WRONG or LOSS or UNNATURAL or TTS | what is wrong | suggested fix (within the limit, same or shorter)

WRONG = meaning differs from zh; LOSS = information, joke or callback in zh is missing; UNNATURAL = not how a native Japanese narrator would say it, or reads like machine text; TTS = likely misread by ElevenLabs (ambiguous kanji readings, counters). Do not rewrite lines that are fine. End with a line "DONE n problems".
"""}[lang]
with open(out,'w',encoding='utf-8') as f:
    f.write(H+'\n')
    for r in rows:
        f.write(f"- {r['id']} (limit {r[cap]} chars)\n  zh: {r['中文']}\n  {lang}: {m.D[r['id']]}\n")
print('wrote',out)
