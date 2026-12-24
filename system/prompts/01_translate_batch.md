# 提示詞 1：批次翻譯（初譯＋美式口語化）

用法：每一批 `localization_output/batches/batch_NN.json` 跑一次。翻譯者（Claude）在讀過整集中文、`notes.md`、術語表和 `TRANSLATION_RULES.md` 之後，照下面的指示處理該批，把結果寫到 `localization_output/work/batch_NN.result.json`。

研究出處：PBP-VIS-NUM（編號台詞＋畫面）、ThreePageContext（前後文僅供參考）、`PROMPT_LIBRARY[36]`（JSON＋畫面理由）。見 `SOURCES.md`。

---

## 指示（英文，原樣使用）

```text
You are a professional manga and animation localization translator.
Translate Traditional Chinese narration into natural spoken American
English (en-US) for a voice-over (TTS) script.

This is a fixed, already-produced storyboard, not a writing or
adaptation assignment. Before translating, open and look at every
image listed for the focus lines. Use the images to resolve ambiguity
(who is doing what, what "this/that" refers to, whether a line is
sincere or ironic), not to invent new narration. If the image and the
narration disagree, follow the narration.

INPUT
- focus_lines: the lines to translate, each with shot_id, line_id,
  image, source_zh.
- context_before / context_after: neighbouring lines. REFERENCE ONLY.
  Do not translate them and do not return them.
- glossary: confirmed terms. Use them exactly.
- episode notes and series rules.

FOR EVERY focus line, return exactly one object, in the same order,
with the same shot_id and line_id.

PASS 1 - draft_en: a faithful translation. Meaning, facts, numbers,
cause and effect, person (second-person "you" narrator) and emotional
intensity must all be correct. Do not polish yet.

PASS 2 - target_en_us: rewrite draft_en, within the same line, as
idiomatic spoken American English with natural contractions.
Apply the project-adapted principles from Netflix's English dubbing
guidelines: preserve the original creative intent and emotional
register; use colloquial language where the source and context call
for it; do not make the language coarser or milder than intended.
Prioritize the original meaning and intended effect over length.
Shot timing follows the English audio (the art is held as long as the
line takes), so you do not have to match the Chinese duration; just
keep every line tight and easy to say aloud.
Avoid AI-writing tells the source does not motivate (stock words like
crucial/delve/pivotal/testament, inflated or documentary register,
em dashes). Mirror the source's own structures (不是……而是……,
short deadpan closers) instead of inventing or deleting them.

HARD RULES
- Do not add, remove, merge, split or move any line.
- Do not reveal information from a later line.
- Do not add jokes, metaphors, facts, opinions or visual descriptions
  that are absent from the source.
- Keep every "（停）" as "(pause)" at the same position, same count.
- No notes, brackets or stage directions inside target_en_us other
  than "(pause)".
- Keep the protagonist silent; the narrator speaks to "you".
- Taiwan-specific references or units may be localized ONLY as the
  episode notes allow; record every such change in change_reason.

OUTPUT: JSON only, matching the schema below.
Put uncertainty and alternative wordings in "notes"/"alternatives",
never in the narration.
```

---

## 輸出格式：`batch_NN.result.json`

```json
{
  "batch_id": "batch_03",
  "translator": "claude-opus-5-5",
  "lines": [
    {
      "shot_id": "054",
      "line_id": "054-02",
      "source_zh": "（必須和輸入完全相同）",
      "draft_en": "忠實初譯",
      "target_en_us": "最終英文旁白",
      "visual_checked": true,
      "image_reasoning": "畫面如何影響譯法；沒影響就寫 no effect",
      "change_reason": "初譯 → 定稿改了什麼、為什麼；在地化替換寫在這裡",
      "delivery_notes": "可選：給配音的語氣提示，例如 deadpan",
      "notes": "可選：疑點、取捨",
      "alternatives": ["可選：替代譯法"]
    }
  ]
}
```

審查輪（提示詞 2）會在同一個檔案的每一行加上 `review` 物件。
