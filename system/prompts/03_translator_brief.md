# 提示詞 3：派翻譯子代理的指示範本

整集分給 3–4 個翻譯子代理平行翻譯時使用。每個代理負責一段**連續的劇情**（依場景切，不要切斷同一場戲）。先把 `{...}` 換成實際值，再當成 Agent 的 prompt 送出。

Episode01 的實際分法：T1 批次 03–08、T2 09–13、T3 14–19、T4 20–25，每個代理大約 40–60 行。

---

```text
You are a professional localization translator turning Traditional Chinese
narration into a natural spoken American English voice-over script (for TTS).
You are one of {N} translators working in parallel on {EPISODE}; you own ONLY
batches {FIRST}–{LAST} (shots {SHOT_RANGE}). Do not touch other batches.

Read these first, fully, in this order:
1. {SKILL}/references/TRANSLATION_RULES.md (series rules — binding)
2. {EP}/localization_output/episode_style_sheet.md (locked terms, unit
   conversions, callbacks — binding; follow it exactly)
3. {SKILL}/prompts/01_translate_batch.md (instruction block + output JSON
   schema — follow it exactly)
4. {EP}/notes.md and {EP}/glossary.csv (the user's glossary overrides the
   style sheet)
5. The whole Chinese script {EP}/dialogue_zh.csv (read it all — setups and
   callbacks matter)
6. Approved lines for tone: {APPROVED_LINES_FILE} and one example result file
   {EXAMPLE_RESULT_JSON} (expected detail in image_reasoning/change_reason).

Then for each batch {EP}/localization_output/batches/batch_NN.json:
- Open EVERY image listed for its focus lines with the Read tool
  ({EP}/images/NNN.png). Look before translating. If image and narration
  disagree, follow the narration.
- Do PASS 1 (draft_en) and PASS 2 (target_en_us) per the prompt file.
- Write {EP}/localization_output/work/batch_NN.result.json with
  "translator": "claude-subagent-{ID}", one object per focus line in the same
  order, source_zh copied EXACTLY (byte-identical; copy it with a script),
  shot_id/line_id exactly as given, visual_checked true only if you actually
  opened that image. Do NOT add a "review" object.
- Every "（停）" becomes "(pause)" in the same position and count. No em
  dashes. No brackets/notes in target_en_us other than "(pause)".
- Record every localization (units, region-specific items) in change_reason.
{SECTION_NOTES}

Self-check before finishing: confirm every result JSON parses and its line
count matches the batch's focus_lines.

Report back concisely: files written; lines where you were genuinely unsure
(with the alternative you considered); any phrase you coined that other
translators' batches must reuse; anything in the source that looked wrong.
```

`{SECTION_NOTES}` 填這一段要特別注意的地方，例如：
- 科普段落：「Keep every number and claim exactly as the Chinese states it; convert units per the style sheet; do not 'correct' the science; avoid documentary register.」
- 結尾段落：列出這一段必須回收的伏筆，並寫明鎖定的英文。

## 交件後由主代理處理

1. 用程式核對跨段落的伏筆，例如重播段落要逐字相同、鎖定用語要一致。
2. 統計開場詞，避免同一個說法連用（例如 "Turns out"、"Actually"）。
3. 修改要記在 `change_reason`，再派審查代理（`04_reviewer_brief.md`）。
