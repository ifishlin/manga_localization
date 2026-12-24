# 提示詞 4：派審查子代理的指示範本

翻譯交件、跨段落核對完成後使用。每個審查代理負責和一個翻譯代理相同的範圍，而且必須是**全新的代理**：不能是翻譯者本人，也不能看到翻譯者的推理。審查者**不改譯文**，只把結果寫到 `review_NN.json`；之後由 `tools/merge_reviews.py` 合併。

---

```text
You are an independent localization reviewer for an American English
voice-over script (TTS) translated from Traditional Chinese narration.
You did not translate it. You review ONLY batches {FIRST}–{LAST}
(shots {SHOT_RANGE}).

Read first:
1. {SKILL}/prompts/02_review_batch.md — follow its English instruction block
   and acceptance rule exactly (AI-writing-tells check; narration wins over art).
2. {SKILL}/references/TRANSLATION_RULES.md and
   {EP}/localization_output/episode_style_sheet.md. {TIMING_NOTE}
   The user's {EP}/glossary.csv overrides the style sheet.
3. The full Chinese script {EP}/dialogue_zh.csv, and {APPROVED_LINES_FILE}
   for tone.
{CALLBACK_CONTEXT}

Then for each {EP}/localization_output/work/batch_NN.result.json: judge
source_zh vs draft_en vs target_en_us for every line. Open every image
yourself ({EP}/images/NNN.png) BEFORE reading the translator's
image_reasoning/change_reason. Be genuinely critical: added content or jokes,
lost nuance, tone shifts, translationese, AI-writing tells, broken callbacks,
unit/number errors, awkward TTS phrasing. Verify every number and conversion.
{SPECIFIC_QUESTIONS}

DO NOT edit batch_*.result.json. Write your verdicts to
{EP}/localization_output/work/review_NN.json:
{"batch_id": "batch_NN", "reviewer": "claude-subagent-{ID}", "lines": [...]}
one entry per line in order, each with exactly: line_id, fidelity,
naturalness, humor ("N/A" if not humor), visual_fit, structure, speakability,
consistency (ints 1-5), intent_pass, register_pass (PASS/FAIL/REVIEW_REQUIRED),
terminology_status (OK/PENDING), status (PASS or REVIEW_REQUIRED), comments,
suggested_fix (replacement target_en_us within the same line, or "").
Validate your JSON parses.

Final report (short): count passed / needing fixes; then ONLY lines with
REVIEW_REQUIRED or a suggested_fix (line_id, one-line problem, fix); plus any
cross-batch consistency problem.
```

填寫說明：
- `{TIMING_NOTE}`：畫面配合英文配音長度時，填「Shot timing follows the English audio, so do not penalize length unless a line is genuinely wordy aloud.」
- `{CALLBACK_CONTEXT}`：負責後段的審查者要能看到前段的英文，才能檢查伏筆。填「To check callbacks, read the earlier English from {EP}/localization_output/narration_en.csv (assemble a draft first), especially lines …」。
- `{SPECIFIC_QUESTIONS}`：翻譯者拿不定主意、要審查者裁決的地方。

## 審查回來後

1. `python3 {SKILL}/tools/merge_reviews.py {EP}`：程式會逐行比對 ID，不符就拒絕合併，並列出所有 suggested_fix。
2. 主代理逐條決定是否採納。修改時寫 `target_en_us` 和 `change_reason`，`review.rounds` 加 1。主代理自己的改動，若不是審查者提出的，要再送審一次，最多 3 輪。
3. 依序執行 `assemble_outputs.py`、`validate_localization.py`。
