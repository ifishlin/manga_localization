# Full-episode review: ja-JP and de-DE (shared brief for reviewers)

Method: SKILL/prompts/06_subtitle_review.md (scores, statuses, JSON format). You review ONE part; read the other parts of
your locale for context and consistency (all of work/<locale>/part_0*.json), but write cues only for your part.

| your part | file to write |
|---|---|
| part_02 (028-01–078-01) | work/<locale>/review_part_02.json — ALSO re-review the part_01 cues listed below |
| part_03 (079-01–134-01) | work/<locale>/review_part_03.json |
| part_04 (135-01–184-01) | work/<locale>/review_part_04.json |

Re-review (part_02 reviewer only; include these cue_ids too): every part_01 cue whose "condensation" contains "REV1"
(they were changed after the trial review). In particular de-DE 009-01.2 and 009-02.1 (延畢 / 系辦 localization).

Cross-part checks to report in global_comments (with cue_ids):
- one rendering per term across parts (terms lists) and callbacks reused verbatim where the Chinese repeats
  (cold-open replay 145–149 = 001–005; 029 ↔ 151; 025 ↔ 046/099/115; 047 ↔ 160; 071 ↔ 080; 011 ↔ 121/182; 013 ↔ 180; 009 ↔ 110)
- ja-JP: 079 「一時停止」 (narrator calls a pause) vs 135 「一時停止」 (freeze-frame): confusing or fine?
- ja-JP: the 138 reading-speed warnings are estimates from the English dub; flag only cues that are genuinely
  too dense to read, and suggest a shorter text that keeps the meaning.
- de-DE: pronoun for the T. rex (es before it is named / er after) consistent and clear?
- Taiwan-specific localizations (延畢, 學貸, 系辦, 雞排, 自助餐, 履歷, 體育學分): natural for the market, same function?

Never edit translator files. Source-text problems: report only.
