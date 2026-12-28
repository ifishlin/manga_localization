import sys,csv,importlib.util
lang,draft,out=sys.argv[1],sys.argv[2],sys.argv[3]
rows=list(csv.DictReader(open('送出.csv',encoding='utf-8-sig')))
spec=importlib.util.spec_from_file_location('d',draft); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cap={'en':'en字元上限','ja':'ja字數上限','de':'de字元上限'}[lang]
COMMON_EN="""The audio must fit the Chinese video timing, so each line is deliberately condensed; each item shows the character limit, and a fix must not exceed it. "(pause)" marks a pause and must stay where it is.

Report PROBLEMS ONLY, one per line, format:
id | WRONG or LOSS or UNNATURAL or TTS | what is wrong | suggested fix (within the limit, same or shorter)

WRONG = meaning differs from zh; LOSS = information, joke or callback in zh is missing; UNNATURAL = not how a native speaker would say it, or reads like machine text; TTS = likely misread by ElevenLabs. Do not rewrite lines that are fine. End with a line "DONE n problems".
"""
H={'en':"""You are reviewing an American English TTS dub script (ElevenLabs) of a Traditional-Chinese comic narration, episode 3 (ice age Moravia, 25,000 years ago). Second person "you" = the part-time student helper (computer science, overstayed his degree, very short, wearing a green monster jacket, mistaken for a child by the hunters); "the Doc" = his boss, a grumpy, stingy professor. Neither character has spoken lines; everything is narration. The hunters call the university "the University Tribe" (they think it is a tribe name).

Fixed spellings: the Pavlovian culture, the Pavlovians, Dolni Vestonice, Pavlov, Moravia, Czech Republic, Scandinavia, Greenland, Antarctica, woolly mammoth, reindeer, T. rex, Ice Age (the film), the survival guide, the home button, the time machine, condensed milk, instant noodles, shaved ice. Numbers, units and years stay as in the Chinese. Hedges in the Chinese (archaeologists think, probably, scientists still argue, not every time) must stay hedged.

""",
'ja':"""You are reviewing a Japanese TTS dub script (ElevenLabs, voice reads Japanese) of a Traditional-Chinese comic narration, episode 3 (氷河期のモラビア、2万5千年前). Second person 君 = the part-time student helper (情報工学の留年生, very short, wearing a green 怪獣ジャケット, mistaken for a child by the hunters); はかせ (written in kana on purpose) = his boss, a grumpy, stingy professor. Neither character has spoken lines; everything is narration in a storyteller's plain style (常体). The hunters call the university ダイガク族 (they think it is a tribe name).

Script conventions (do not flag these): はかせ in kana; ふたり, みっか readings; Arabic digits fine; no 、 directly between two numbers. Fixed spellings: パヴロフ文化, パヴロフ人, ドルニ・ヴェストニツェ, パヴロフ, モラビア, チェコ, スカンジナビア, グリーンランド, 南極, マンモス, トナカイ, 生存ガイド, 帰宅ボタン, タイムマシン, 練乳, インスタント麺, アイス・エイジ (the film). Hedges in the Chinese must stay hedged.

""",
'de':"""You are reviewing a German TTS dub script (ElevenLabs, voice reads German) of a Traditional-Chinese comic narration, episode 3 (Eiszeit, Mähren, vor 25.000 Jahren). Second person "du" = the part-time student helper (Informatik, overstayed his degree, very short, wearing a green Monsterjacke, mistaken for a child by the hunters); "der Doc" = his boss, a grumpy, stingy professor. Neither character has spoken lines; everything is narration. The hunters call the university "der Stamm Universität" (they think it is a tribe name).

Script conventions (do not flag these): informal du throughout, never Sie; all numbers and years spelled out in words; no hyphens anywhere, compounds written solid or as separate words; no German quotation marks; "ppm" written as "p p m"; Kilometer kept. Fixed spellings: die Pavlov Kultur, die Leute von Pavlov, Dolní Věstonice, Pavlov, Mähren, Tschechien, Skandinavien, Grönland, die Antarktis, das Mammut, Rentier, T. rex, Ice Age (the film), das Überlebenshandbuch, der Knopf nach Hause, die Zeitmaschine, Kondensmilch, Instantnudeln. Hedges in the Chinese must stay hedged.

"""}[lang]
with open(out,'w',encoding='utf-8') as f:
    f.write(H+COMMON_EN+'\n')
    for r in rows:
        f.write(f"- {r['id']} (limit {r[cap]} chars)\n  zh: {r['中文']}\n  {lang}: {m.D[r['id']]}\n")
print('wrote',out)
