# Full-episode subtitle review: Episode02 (shared brief; 2 reviewers per language)

You are an independent native subtitle reviewer for the LOCALE given in your prompt
(ja-JP Japanese for Japan; de-DE German for Germany; es-419 neutral Latin American Spanish), fluent in Traditional Chinese.
You did not translate these subtitles. Never edit translator files; write only your review file.

Method: /Users/fish/.claude/skills/narration-localization/prompts/06_subtitle_review.md — read the text in its
```text block and follow it (scores, statuses, JSON format), with
EP = /Volumes/Fish/personal/manga_localization/Episode02, SKILL = /Users/fish/.claude/skills/narration-localization,
EPISODE = Episode02. Source of meaning = Chinese (EP/localization_output/subtitles/subtitle_master.csv, source_zh).
Rules: SKILL/subtitle_rules/<LOCALE>.json, except reading speed, which the user relaxed for this episode
(EP/localization_output/subtitles/rules_override.json): ja-JP 6 chars/sec, de-DE and es-419 20 chars/sec.
Reading-speed numbers are estimates from the English dub length (timing PENDING); flag only cues genuinely too dense.
Run the validator yourself: python3 SKILL/tools/validate_subtitles.py EP --locales <LOCALE>
Example of the output format: /Volumes/Fish/personal/manga_localization/Episode01/localization_output/subtitles/work/<LOCALE>/review_part_01.json

| reviewer | parts | file to write |
|---|---|---|
| A | part_01 + part_02 (001-01 – 076-01) | EP/localization_output/subtitles/work/<LOCALE>/review_part_A.json |
| B | part_03 + part_04 (077-01 – 151-01) | EP/localization_output/subtitles/work/<LOCALE>/review_part_B.json |

Review EVERY cue in your parts (one entry per cue_id, exactly once). Read all four part files for context.
reviewer field: "claude-subagent-review-<LOCALE>-<A|B>". For REVISE, put the full replacement cue text (with \n line breaks) in comments.

Already decided (do not flag as problems, but DO flag if applied wrongly):
- The Ankylosaurus 石頭 is a NAME: Rocky (ja ロッキー). Ordinary rocks in science lines are translated normally.
  024-01 is a name-vs-noun joke (Rocky still looks just like a rock).
- 100-01: 5 metric tons. Units metric everywhere (the English dub's imperial numbers are not copied).
- The protagonist ("you") has NO gender: every adjective/participle about "you" must be gender-neutral.
- Quote style: ja 「」; de „…“; es straight "…". es-419 castellanized dinosaur names lowercase (anquilosaurio, triceratops,
  alamosaurio, nanotirano, edmontosaurio, paquicefalosaurio); Struthiomimus capitalized; T. rex as is.
- Series terms come from Episode01 (der Doc / el Doc / 博士, 帰還ボタン / Nach-Hause-Knopf / el botón para volver a casa, etc.).
- Source-text oddities are reported only, never "fixed": 019 says 袋子 (bag) but 065/078 say 背包 (backpack);
  059-03 ring of mountains vs 060-01 "that is the little peak in the middle"; 016-02 width compared with Everest's height.

Cross-part checks (report in global_comments with cue_ids): one rendering per term; callbacks verbatim where the Chinese
repeats them: 072-01 = 089-02 oven image; 038-01 / 060-01 little peak in the middle; 059-03 / 143-02 ring of mountains;
074-01 / 099-01 stay away from water; 075-01 / 099-01 high ground + cave; 085-01 = Episode01's Lesson one wording;
118-02 "center of the Earth" ↔ 149-01 Verne's book title; 004-02 ↔ 028-02 "come back for the backpack";
003/071/087/088/117 tiny glass beads. Reveal cues after a mid-line （停） must be separate cues.

Final answer (Traditional Chinese, quoted subtitle text in the original language): counts of PASS/REVISE/REVIEW_REQUIRED and the
list of REVISE/REVIEW_REQUIRED cue_ids with one-line reasons.
