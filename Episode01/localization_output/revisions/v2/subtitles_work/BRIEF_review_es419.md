# Full-episode review: es-419 (shared brief for 2 reviewers)

You are a native Latin American Spanish subtitle reviewer (neutral LatAm Spanish, audience includes US Hispanics).
Method: ~/.claude/skills/narration-localization/prompts/06_subtitle_review.md (scores, statuses, JSON format) — read it first.
Example of the output format: work/ja-JP/review_part_02.json.
EP = /Volumes/Fish/personal/manga_localization/Episode01. Source of meaning = Chinese (`subtitles/subtitle_master.csv`, source_zh).
Rules: ~/.claude/skills/narration-localization/subtitle_rules/es-419.json.

| reviewer | parts | file to write |
|---|---|---|
| A | part_01 + part_02 (001-01–078-01) | work/es-419/review_part_A.json |
| B | part_03 + part_04 (079-01–end) | work/es-419/review_part_B.json |

Review EVERY cue in your parts (one entry per cue). Read all four part files for context.

Already decided by the coordinator (do not flag as problems, but do flag if applied wrongly):
- The protagonist ("tú") has NO gender: every adjective/participle about "tú" must be gender-neutral.
- Straight double quotes "…" everywhere; final period after the closing quote.
- Castellanized dinosaur names lowercase (anquilosaurio, estegosaurio, paquicefalosaurio, edmontosaurio, triceratops); Struthiomimus capitalized; T. rex as is.
- 145-01–148-01 copy 001-01–004-01 verbatim (cold-open replay).
- Metric units (the English dub's imperial numbers are not copied).

Cross-part checks (report in global_comments with cue_ids): one rendering per term; callbacks verbatim where the
Chinese repeats (029↔151; 025↔046/099/115; 047↔160; 071↔080; 011↔121/182; 013↔180; 009↔110; 006↔149);
Taiwan-specific localizations (延畢, 學貸, 系辦, 雞排, 自助餐, 履歷, 體育學分) natural for LatAm/US Hispanics with the same
function; regionalisms that are not neutral (plátano/banana, renta, papitas, celular, etc.) — flag only real problems.
Reading-speed warnings are estimates from the English dub; flag only cues genuinely too dense.

Never edit translator files. Write only your review file. Final answer: counts of PASS/REVISE/FAIL and the list of REVISE/FAIL cue_ids with one-line reasons.
