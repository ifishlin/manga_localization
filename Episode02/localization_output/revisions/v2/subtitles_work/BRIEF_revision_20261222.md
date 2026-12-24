# Subtitle revision 2026-12-22: retranslate 3 lines only (shared brief, one translator per locale)

EP = /Volumes/Fish/personal/manga_localization/Episode02
SKILL = /Users/fish/.claude/skills/narration-localization

The Chinese narration changed after delivery v1 in three places. `revision.py carry` has already
marked the affected cues and lines as `"stale": true` inside the part files (old text kept in
`old_text` / `old_full_translation`). Everything else in the part files is final and reviewed:
**do not touch any other line or cue.**

| line_id | new Chinese (translate from THIS) | what changed vs v1 | cues to rewrite |
|---|---|---|---|
| 016-01 | 其實呢，它是一顆小行星，叫做「希克蘇魯伯」，在馬雅語裡，有人說是「惡魔的尾巴」。 | the pronunciation note 念作「希克蘇魯伯」 is gone; new: in the Maya language, *some say* it means "the devil's tail" (the meaning is disputed, so keep the hedge 有人說) | 016-01.1 (you may split into 016-01.1 + 016-01.2 if one cue would break the rules; keep cue ids in the form 016-01.N) |
| 017-01 | 而它會斜斜地，從東北邊衝下來，撞進一片淺海，就是今天墨西哥的猶加敦半島。 | it slams into a **shallow sea**, which is *today's* Yucatan Peninsula in Mexico (back then it was sea) | 017-01.1, 017-01.2 (two cues, keep both ids; adjust the split as needed) |
| 130-03 | 植物長不出來，吃植物的恐龍先餓死，吃肉的恐龍也跟著沒東西吃。 | NEW line after 130-02 (plants can't grow → plant-eating dinosaurs starve first → meat-eating dinosaurs then have nothing to eat) | 130-03.1 (add 130-03.2 if needed) |

English dub text (reference only, subtitles are translated from the Chinese):
- 016-01: Actually, it's an asteroid called Chicxulub. In Mayan, some say the name means "the devil's tail."
- 017-01: And it's going to come in at an angle from the northeast and slam into a shallow sea. Today, that's the Yucatan Peninsula in Mexico.
- 130-03: Plants can't grow. The plant-eating dinosaurs starve first, and then the meat-eaters run out of food too.

## Method
1. Read the text block in `SKILL/prompts/05_subtitle_translate.md` and follow it (register, condensation, line breaks).
2. Rules: `EP/localization_output/subtitles/subtitle_rules/<LOCALE>.json`, plus the user's override
   `EP/localization_output/subtitles/rules_override.json` (reading speed relaxed: ja-JP 6 chars/s, de-DE and es-419 20 chars/s).
   Timing is PENDING right now (new audio not yet made), so reading-speed is estimated from the English; just keep cues compact.
3. Context: `EP/localization_output/subtitles/subtitle_master.csv` (lines 014–019 and 128–132), and your locale's
   `work/<LOCALE>/part_01.json` (016, 017) and `part_04.json` (130). Keep the terms already used in those files
   (e.g. the existing rendering of Chicxulub, the Yucatan Peninsula, dinosaurs, "you"), the same quote style, metric units,
   gender-neutral "you".
4. Images (open them): `EP/images/016.png` (chalkboard: asteroid vs Mount Everest), `EP/images/017.png` (chalk map,
   arrow from the upper right to an X on the Yucatan; the sea is not drawn, narration wins), `EP/images/130.png` (dead palm on a cracked island).

## What to write (edit in place with a small Python script, never retype the whole file)
In `work/<LOCALE>/part_01.json`: for 016-01 and 017-01 set `lines[].full_translation` (+ `notes`), set the `cues[].text`
for 016-01.1, 017-01.1, 017-01.2, write a short `condensation` note, and **delete the keys `stale`, `old_text`,
`old_full_translation`** from those objects. If you split 016-01 into two cues, insert the new cue right after 016-01.1 with
`source_line_ids: ["016-01"]`.
In `work/<LOCALE>/part_04.json`: fill 130-03 (`full_translation`, `notes`) and cue 130-03.1 (`text`, `condensation`), delete the
`stale` keys, add 130-03.2 after it only if needed. Keep the `condensation` of 130-03.1 starting with "NEW LINE after v1" replaced by your own note.
Do not change any other object. Do not change `terms` except to add a new term if you coin one (e.g. the Maya language, devil's tail).

## Finish
Run: `python3 SKILL/tools/validate_subtitles.py EP --locales <LOCALE>` and fix every error for 016-01, 017-01, 130-03
(errors mentioning "stale" must be gone; errors about timing PENDING are expected and not yours).
Final answer (Traditional Chinese, keep the subtitle text in the target language): the new full_translation and cue text for the
three lines, the validator result for your locale, and any doubt (e.g. how you rendered "the Maya language" / "devil's tail").
