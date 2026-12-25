# Full-episode subtitle run: ja-JP and de-DE (shared brief for all translators)

Lines 001-01–027-01 are DONE (trial, reviewed, fixed): `work/<locale>/part_01.json`. Do not edit part_01.
The rest is split into three ranges, each done by one translator per language, in parallel:

| part | lines | scenes |
|---|---|---|
| part_02 | 028-01 – 078-01 (59 lines) | EP1R-04 (end) – EP1R-09 |
| part_03 | 079-01 – 134-01 (61 lines) | EP1R-10 – EP1R-14 |
| part_04 | 135-01 – 184-01 (56 lines) | EP1R-15 – EP1R-20 |

## Consistency with part_01 (binding)

Read your locale's `part_01.json` fully before translating: its `terms`, cue style, and line-break habits are the standard.
Reuse every term in its `terms` list exactly. When the Chinese repeats or calls back an earlier line, reuse the
earlier subtitle wording verbatim where the Chinese is verbatim (check `episode_style_sheet.md` → callbacks).

Known callbacks that cross parts:
- 145–149 replay the cold open (001-01–005-01): copy the part_01 cue texts for the repeated Chinese exactly
  (adapt only where the Chinese actually differs).
- 博士's lessons: ja 「講義その１／講義その２／講義その３」, de „Lektion eins / zwei / drei“.
- 「不大不小、剛剛好」: ja 「ちょうどいいサイズ」, de „genau die richtige Größe“.
- 延畢 callbacks: ja 「２年留年」; de reuse the idea “should have graduated two years ago”
  (part_01: „du hättest schon vor zwei Jahren fertig sein sollen“), shortened as needed.
- 系辦 callbacks: ja 「教務課の職員」; de „jemand vom Prüfungsamt“ (gender-neutral; never Sachbearbeiterin).
- 「他上一次也說會付錢」 callback (around 180): ja 「前回もそう言っていた」系; de „Das hat er letztes Mal auch gesagt.“
- 充電線: ja 「充電ケーブル」, de „Ladekabel“. 回家按鈕: give one term and keep it (record in terms).
- Second person: ja 「君」, de „du“. 博士: ja 「博士」, de „der Doc“.

New terms you coin (dinosaur names, the home button, the survival guide, etc.): list them in `terms`. The main
agent reconciles terms across parts afterwards; prefer the standard name in your language.

## Lessons from the trial reviews (avoid these)

- Never drop the subject when it makes the sentence attach to the wrong thing (ja 010: "who gave what").
- Speech register must fit the speaker's mood (the Doc is excited, not complaining).
- No repeated word inside one cue.
- German line breaks: never split article/adjective from noun, "genau / der", "auf … auf", or an auxiliary
  from its participle ("hat er auch / gesagt"); never end line 1 on a bare number ("vor 200 / Millionen").
- Do not drop "dich/you" when the joke is about *you*.
- Keep the deadpan connectors (而且啊 → ja しかも / de obendrein) when they carry the comic timing.
- （停） reveals: the part after a mid-line （停） is its own cue. Do not merge it back.
- Taiwan-specific items: localize to the same function for your market and say so in "notes".

## Your output

`work/<locale>/part_0N.json` in the format of part_01 (terms, lines with full_translation + notes, cues, omitted_line_ids).
cue_id = "<first line_id>.<n>". Then run
`python3 ~/.claude/skills/narration-localization/tools/validate_subtitles.py <EP> --locales <locale>`
(no --trial). Errors for lines OUTSIDE your range are expected while other parts are unfinished
("no subtitle cue" / "missing full translation"): ignore those; fix every error inside your range.
