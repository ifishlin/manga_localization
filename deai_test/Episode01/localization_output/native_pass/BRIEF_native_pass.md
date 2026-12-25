# Native-ear pass — Episode01 English dub script

You are an American English voice-over script editor (native speaker, US). The script below is an English TTS dub of a Taiwanese comic-style kids/family science animation ("How to survive history": a stickman time-traveler in the Late Cretaceous running from a T. rex). It will be read by an ElevenLabs TTS voice. Images do not change; only the narration is replaced.

The translation is already faithful and reviewed. Your ONLY job: find wording a native American narrator would NOT naturally say — translationese, stiff or Chinese-shaped phrasing, odd collocations, British-isms, outdated slang, awkward rhythm when read aloud, jokes that don't land in English, words a TTS voice will stumble on.

## Files (read-only — do NOT edit any file)
- Script: `/Volumes/Fish/personal/manga_localization/Episode01/localization_output/narration_en.csv` (columns: image, speaker, source_zh, shot_id, line_id, target_en_us)
- Style sheet: `/Volumes/Fish/personal/manga_localization/Episode01/localization_output/episode_style_sheet.md`
- Rules: `/Users/fish/.claude/skills/narration-localization/references/TRANSLATION_RULES.md` (skim §5 on dubbing/AI tells)

Only review lines in YOUR RANGE (given at the bottom). Read neighbors for context.

## Hard limits (do not suggest changes that break these)
- Never change facts, numbers, names, story, order, or where a joke/punchline lands. Each line stays the same line.
- Keep `(pause)` / `<break .../>` markers exactly where they are.
- Fixed terms: 博士 = "the Doc"; 回家按鈕 = "the home button"; imperial units with metric alongside for key science numbers; T. rex spelling as in the script.
- Length: a suggestion should be about the same spoken length (±15%), since images are timed to it.
- Don't rewrite lines that are already natural. Most lines should get no comment. Taste-only rewordings are not wanted.

## Output
Write ONLY a JSON array to stdout as your final answer (no prose around it), one object per line you'd change:
```
{"line_id":"023-01","severity":"must|should","problem":"short reason a native ear trips here","current":"exact current phrase","suggested":"replacement phrase","full_line":"the whole new line"}
```
`must` = sounds clearly non-native or confusing when heard; `should` = noticeably stiff, a native writer would fix it. If nothing in your range needs fixing, return `[]`.

## YOUR RANGE
