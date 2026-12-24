# Full-episode subtitle run: Episode02, ja-JP / de-DE / es-419 (shared brief, 4 parallel translators per language)

Base instructions = the prompt template /Users/fish/.claude/skills/narration-localization/prompts/05_subtitle_translate.md
(read the text inside its ```text block and follow it), with:
- EP = /Volumes/Fish/personal/manga_localization/Episode02 ; SKILL = /Users/fish/.claude/skills/narration-localization
- EPISODE = Episode02 (stickman science comedy for YouTube, general audience; Chicxulub asteroid)
- LOCALE / LANGUAGE: given in your one-line prompt. Audience: ja-JP Japan; de-DE Germany; es-419 Latin America (neutral).
- Rules file: SKILL/subtitle_rules/<LOCALE>.json, BUT reading speed is overridden for this episode by the user
  (EP/localization_output/subtitles/rules_override.json): ja-JP 6 chars/sec, de-DE and es-419 20 chars/sec.
  Max chars per line and all punctuation rules stay as in the rules file.
- PART_COUNT = 1: you write ONLY your own part file EP/localization_output/subtitles/work/<LOCALE>/part_0N.json.
  Format = exactly like Episode01's finished files, e.g.
  /Volumes/Fish/personal/manga_localization/Episode01/localization_output/subtitles/work/<LOCALE>/part_01.json
  (keys: locale, translator, terms, lines[{line_id, full_translation, notes}],
  cues[{cue_id, source_line_ids, text, condensation}], omitted_line_ids). translator = "claude-subagent-<LOCALE>-pN".

| part | lines | scenes |
|---|---|---|
| part_01 | 001-01 – 036-02 | S00–S04 (cold open, bills, the Doc, back to the Cretaceous, Alamosaurus/Nanotyrannus) |
| part_02 | 037-01 – 076-01 | S05–S08 (moon craters history, the impact, the survival guide's list) |
| part_03 | 077-01 – 122-01 | S09–S12 (earthquake, glass beads, fire, the escape, the cave, going home) |
| part_04 | 123-01 – 151-01 | S13–S16 + post-credits egg (aftermath, how scientists found out, the Doc doesn't pay, next episode) |

Read the WHOLE EP/localization_output/subtitles/subtitle_master.csv first (setups and callbacks cross parts),
plus EP/localization_output/episode_style_sheet.md (callbacks) and EP/notes.md. Translate from the Chinese
(source_zh); the English (final_audio_text) is only what the viewer hears — don't contradict it, don't translate from it.

## Series terms (binding): reuse Episode01's subtitle terms for your locale
Episode01 is the same series. Read the "terms" lists in
/Volumes/Fish/personal/manga_localization/Episode01/localization_output/subtitles/work/<LOCALE>/part_0*.json
and reuse those renderings exactly for: 你 (ja 君 / de du / es tú), 博士 (ja 博士 / de der Doc / es el Doc),
回家按鈕 (ja 帰還ボタン / de Nach-Hause-Knopf, short der Knopf / es el botón para volver a casa, short el botón),
生存指南 (ja サバイバルガイド / de Überlebenshandbuch / es la guía de supervivencia), 洋芋片 (ja ポテチ / de Chips / es papitas),
背包 (ja リュック / de Rucksack / es mochila), 拍一下 (ja たたく / de draufhauen / es darle un golpe),
學生證 (ja 学生証 / de Studentenausweis / es credencial de estudiante), 收據 (ja 領収書 / de Quittung / es recibo),
帳單 (ja 請求書 / de Rechnung / es cuenta por pagar), 小行星 (ja 小惑星 / de Asteroid / es asteroide),
甲龍 (ja アンキロサウルス / de Ankylosaurus / es anquilosaurio), its tail club (ja 尻尾のハンマー / de Schwanzkeule / es la maza de la cola),
三角龍 (ja トリケラトプス / de Triceratops / es triceratops), 腫頭龍, 似鴕龍, 暴龍 (T. rex; ja ティラノサウルス),
鴨嘴龍 (ja エドモントサウルス / de Edmontosaurus / es edmontosaurio), 地獄溪 Hell Creek (ja ヘルクリーク), 白堊紀 (ja 白亜紀 / de Kreidezeit / es Cretácico).

## Episode02 decisions (binding for all parts and languages)
- **The Ankylosaurus 石頭 is a NAME in this episode: Rocky** (ja ロッキー; de Rocky; es Rocky). Not "der Stein"/"la roca".
  In Episode01 the hero mistook it for a rock. 024-01 「三天沒見，石頭還是一顆石頭」 = Rocky still looks just like a rock
  (name vs. common noun joke: ja 「ロッキーは相変わらず岩そのもの」-type; de „Rocky ist immer noch … ein Stein.“; es "Rocky sigue siendo... una roca.").
  Ordinary rocks in the science parts (石頭 meaning rock/stone, e.g. 043, 044, 056, 062, 064, 135, 142) are translated normally.
- 100-01: 石頭五公噸重 → 5 metric tons (ja ５トン, de fünf Tonnen, es cinco toneladas).
- 小玻璃珠／玻璃珠雨 (003, 071, 087, 088, 117): one term, e.g. ja 小さなガラス玉 / de Glasperlen / es cuentas de vidrio — pick and record.
- 072-01 and 089-02 share the image 「烤得像一台開到最強火的烤箱」: same wording in both.
- 038-01 「坑中間的小山」 and 060-01 must use the same word (ja 中央の小さな山 / de kleiner Berg in der Mitte / es montañita en el centro, or similar).
- 059-03 「一圈環狀的山」 and 143-02 「那圈環狀的山」: same term.
- 074-01 「不要待在水邊」 and 099-01: same wording. 075-01 high ground + cave and 099-01: same.
- 085-01 calls back Episode01 Lesson one 「越大隻的，跑得越慢」: reuse Episode01's subtitle wording for that lesson
  (find it in Episode01 part files, search source_zh containing 越大隻的).
- 118-02 「通到地心」 and 149-01 《地心冒險》 (Jules Verne, Journey to the Center of the Earth: ja 『地底旅行』, de „Die Reise zum Mittelpunkt der Erde“, es "Viaje al centro de la Tierra"): keep the link audible.
- 016-01: name Chicxulub and its pronunciation note 念作「希克蘇魯伯」: in subtitles give the standard name
  (ja チクシュルーブ; de/es Chicxulub) and you may drop the pronunciation note if it doesn't make sense for your market (record in notes).
- 093-01 「（見上集）」 is spoken narration (the hat was stolen in Episode01): render it as words, no brackets.
- 108-02 「衝擊波（音爆）」: the parenthesis is narration content; render without brackets.
- 077-02 「關我屁事」: blunt, a bit rude, no swearing.
- Units metric (the English dub's miles/pounds/Fahrenheit are NOT copied). 129-02 is a drop of nearly 30 °C.
- The protagonist ("you") has NO stated gender: keep every adjective/participle about "you" gender-neutral (de, es especially).
- Quote style: ja 「」; de „…“; es straight double quotes "…" with the final period after the closing quote.
- es-419: castellanized dinosaur names lowercase (anquilosaurio, triceratops, paquicefalosaurio, edmontosaurio, alamosaurio, nanotirano or Nanotyrannus — choose one and record); Struthiomimus capitalized; T. rex as is.

## Lessons from Episode01 reviews (avoid)
- Don't drop the subject if the sentence then attaches to the wrong person.
- No repeated word inside one cue. Keep "you" when the joke is about you.
- （停） reveals: the text after a mid-line （停） is its own cue.
- Line breaks: never split article/adjective from noun, a number from its unit, or an auxiliary from its participle; don't end line 1 on a bare number.

## Finish
Validate: python3 SKILL/tools/validate_subtitles.py EP --locales <LOCALE>
Errors for lines OUTSIDE your range are expected (other parts in progress) — ignore them; fix every error inside your range.
Final answer (Traditional Chinese, except quoted subtitle text): file written, cue count, remaining warnings in your range,
the terms you coined, any doubts (callbacks that must match another part).
