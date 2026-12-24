# Episode01: subtitle cues must not cross the 5 picture cuts inside spanning lines (one fixer per language)

EP = /Volumes/Fish/personal/manga_localization/Episode01 ; tools = /Users/fish/.claude/skills/narration-localization/tools
Five narration lines span two or three picture cells (the cells were split after translation): 022-01 (3 cells),
023-01, 095-01, 101-02, 111-01 (2 cells each). Their subtitle cues still follow the old grouping, so some cues run
across a picture cut. The user wants this fixed. The tools now support it:
- the subtitle master has "cuts_ms" for these lines (from the final English video), and
- every cue of such a line must carry "cell_piece": 1 for text belonging to the first cell, 2 for the second, 3 for the third.
  assemble times each piece's cues inside that cell only, so text for the new cell starts exactly at the cut.

Data for your LOCALE (pieces with cell, start/end ms, seconds, the Chinese text of each piece, the English of each piece,
your current cues of the line, and a per-piece character budget = reading speed x piece seconds x 0.93):
/private/tmp/claude-501/s/203347401712/scratchpad/ep1_cuts.json  (keys: line_id → pieces, and <LOCALE> → cues, budget_per_piece)

What to do, only for these 5 lines, in EP/localization_output/subtitles/work/<LOCALE>/part_0*.json:
1. Give every cue of each of the 5 lines a "cell_piece" integer. The piece is decided by the Chinese: a cue belongs to
   the piece whose Chinese text it translates. A cue that mixes text from two pieces must be re-split at the piece
   boundary (use the English piece boundaries as a guide: the English SRT already breaks there).
2. Re-word only if needed: each piece's cues together must fit the piece's budget (reading speed ja 6 chars/s,
   de/es 20 chars/s, user-relaxed rules) and every cue must last 0.833–7.0 s (a piece longer than ~7 s needs at least
   2 cues). Keep meaning, numbers, names, jokes, reveal order and the locale rules (chars per line, 2 lines max,
   punctuation, quote style, gender-neutral "you").
3. cue_ids of a changed line are renumbered <line_id>.1, .2, … in order. Keep "source_line_ids": [line_id].
4. In every changed cue's "condensation" append "REV-CUT: <split/moved/reworded what>"; cues you only tagged with
   cell_piece need no note.
5. Touch nothing else.

Check:
  python3 tools/assemble_subtitles.py EP --fps 25
  python3 tools/validate_subtitles.py EP --locales <LOCALE> --fps 25 --video-ms 1444000
Iterate until your locale shows 0 errors (other locales may still have errors while other fixers work; ignore them).
The validator now reports "crosses the picture cut" for any cue that starts before a cut and ends >0.3 s after it.

Final answer (Traditional Chinese; quoted subtitle text in the original language): error count for your locale, and a
table per line: cue_id, cell_piece, before → after text (only cues whose text or split changed).
