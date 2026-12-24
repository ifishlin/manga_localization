# Full-episode subtitle run: es-419 (shared brief for the 4 parallel translators)

Base instructions = the prompt template `~/.claude/skills/narration-localization/prompts/05_subtitle_translate.md`
(read the text inside its ```text block and follow it), with:
- EP = /Volumes/Fish/personal/manga_localization/Episode01 ; SKILL = ~/.claude/skills/narration-localization
- LOCALE = es-419, LANGUAGE = neutral Latin American Spanish (audience: Spanish speakers in the US and Latin America)
- Rules file: SKILL/subtitle_rules/es-419.json (42 chars/line, 2 lines, 17 cps, no `;`, never `?!`, opening ¿ ¡, metric, numbers 1–10 in words)
- You write ONLY your own part file (range below). Format = exactly like `subtitles/work/de-DE/part_01.json`
  (keys: locale, translator, terms, lines[{line_id, full_translation, notes}], cues[{cue_id, source_line_ids, text, condensation}], omitted_line_ids).

| part | lines |
|---|---|
| part_01 | 001-01 – 027-01 |
| part_02 | 028-01 – 078-01 |
| part_03 | 079-01 – 134-01 |
| part_04 | 135-01 – 184-01 (last line) |

Read the WHOLE subtitle_master.csv first (setups and callbacks cross parts). The German and Japanese parts
(`work/de-DE/`, `work/ja-JP/`) are finished and reviewed: you may look at how they split cues and condensed,
but translate from the Chinese, not from them.

## Fixed terms (binding for all four parts — use exactly)
| zh | es-419 |
|---|---|
| 你 (narrator → viewer) | tú |
| 博士 | el Doc |
| 暴龍 | T. rex (first mention may be "tiranosaurio"; afterwards T. rex) |
| 白堊紀 / 侏羅紀 | Cretácico / Jurásico |
| 回家按鈕 | el botón para volver a casa (short: el botón) |
| 第一課／第二課／第三課 | Lección uno / dos / tres |
| 不大不小、剛剛好 | del tamaño justo |
| 延畢兩年 (callbacks) | idea "deberías haberte graduado hace dos años" (shorten as needed, same wording each callback) |
| 系辦的助理 | alguien de la oficina de la facultad |
| 生存指南 | la guía de supervivencia |
| 遇到暴龍的三個求生秘訣 | «Tres trucos para sobrevivir a un T. rex» ; 秘訣一/二/三 = Truco uno / dos / tres |
| 第一招／第二招 | Táctica uno / dos |
| 充電線 | cable del cargador |
| 電擊槍 | pistola eléctrica |
| 碼表 | cronómetro |
| 洋芋片 | papitas |
| 雞排 (自助餐檯上的最後一塊雞排) | the last piece of fried chicken at the buffet → "la última pieza de pollo frito del bufé" |
| 學分 / 體育學分 | créditos / créditos de Educación Física |
| 拉桿 | la palanca |
| 地獄溪 / 蒙大拿 / 洛磯山 | Hell Creek / Montana / las Montañas Rocosas |
| 希爾特 / 亞歷山大 | la científica alemana Hirt / el zoólogo británico Alexander |
| dinosaur names | standard Spanish: Triceratops, Anquilosaurio, Edmontosaurio, Estegosaurio, Paquicefalosaurio, Struthiomimus, raptor |

Other new terms: put in your `terms` list; I reconcile afterwards.

## Lessons from ja/de reviews (avoid)
- Don't drop the subject if the sentence then attaches to the wrong person.
- The Doc is excited, not complaining. Keep the narrator's deadpan teasing.
- No repeated word inside one cue. Keep "you/te" when the joke is about you.
- （停） reveals: text after a mid-line （停） is its own cue.
- Line breaks: never split article/adjective from noun or a number from its unit; don't end line 1 on a bare number.
- Taiwan-specific items: localize to the same function for a LatAm/US-Hispanic audience; say so in notes.
- Lines 145–149 replay the cold open (001–005). part_04: translate them as usual; I will copy part_01's cues over afterwards where the Chinese is identical.

## Finish
Validate: `python3 ~/.claude/skills/narration-localization/tools/validate_subtitles.py /Volumes/Fish/personal/manga_localization/Episode01 --locales es-419`
Errors for lines OUTSIDE your range are expected (other parts in progress) — ignore them; fix every error inside your range.
Final answer: one short paragraph: file written, cue count, remaining warnings in your range, any doubts.
