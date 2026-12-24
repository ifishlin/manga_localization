# Episode02 subtitle timing fixes (one fixer per language)

Real timing from the final English video is now in (timing VERIFIED). Validation found cues that break the
(user-relaxed) limits: ja-JP 6 chars/sec, de-DE and es-419 20 chars/sec (rules_override.json), duration 0.833–7.0 s.
Your error list: /private/tmp/claude-501/s/203347401712/scratchpad/yt/errs.json → key = your LOCALE.
Each entry: cue, err, line, line_sec (real duration of the whole line), line_chars (current total), max_chars
(budget for the line's cues together), cues (all current cues of that line).

How timing works: every cue of one line shares the line's real duration in proportion to its text length, so for
reading speed the WHOLE line must fit: make the line's cues total about 5% UNDER max_chars (margin for frame gaps).

Fix only the listed lines, in EP/localization_output/subtitles/work/<LOCALE>/part_0*.json
(EP = /Volumes/Fish/personal/manga_localization/Episode02):
- cps too high → condense that line's cue text. Keep facts, numbers, names, punchlines, reveal order and the series
  terms; drop filler first. Meaning source = Chinese (subtitles/subtitle_master.csv, source_zh). Keep all rules
  (chars per line, max 2 lines, punctuation, quote style, gender-neutral "you", Rocky).
- cue longer than 7 s → split it into two cues at a natural phrase boundary (cue_ids of that line renumbered
  <line_id>.1, .2 …, same source_line_ids).
- cue shorter than 0.833 s → merge it with the neighbouring cue of the same line (renumber), within the line limits.
- Do not change cues that are not in your list, except other cues of the same line when needed.
- In every changed cue's "condensation" append: "REV2-TIMING: <what you cut/split/merged>".
- Callbacks: 072-01 = 089-02 wording, 074-01/099-01, 145-01 etc. If you change one side of a callback that the
  style sheet locks, say so in your report (don't silently break it).

Check: run
  python3 /Users/fish/.claude/skills/narration-localization/tools/assemble_subtitles.py EP --fps 25
  python3 /Users/fish/.claude/skills/narration-localization/tools/validate_subtitles.py EP --locales <LOCALE> --fps 25 --video-ms 1162480
and iterate until your locale has 0 errors. (Other locales may still have errors from other fixers working in parallel; ignore those.)

Final answer (Traditional Chinese; quoted subtitle text in original language): your locale's error count, and a table of
every changed cue: cue_id, before, after, what was dropped (if anything).
