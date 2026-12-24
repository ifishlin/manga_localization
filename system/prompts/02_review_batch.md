# 提示詞 2：獨立審查

用法：一批的翻譯完成後跑一次。審查時要**重新**對照中文原文、圖片、`draft_en` 和 `target_en_us`，不能只檢查英文文法。審查結果寫回同一個 `batch_NN.result.json`，在每行加上 `review` 物件。

可以的話，用另一個子代理（subagent）來審查，讓審查者看到的只有原文、圖片和譯文，看不到翻譯者的推理過程。這樣比較能看出問題（呼應研究中 `SelfRankingGPT4TranslatorJSON` 的重新評估做法）。

---

## 指示（英文，原樣使用）

```text
You are an independent localization reviewer for an American English
voice-over script translated from Traditional Chinese narration.

For each line, compare: source_zh, the linked image, draft_en,
target_en_us. Open the images yourself. Judge the translation, not
just the English grammar.

Score 1-5 (5 = very good, 1 = serious problem):
  fidelity      meaning, facts, numbers, cause/effect, person kept
  naturalness   sounds like a real American narrator, no translationese
  humor         setup/punchline/irony kept, nothing added (N/A if none)
  visual_fit    consistent with the image, no contradiction
  structure     same line, nothing moved; "(pause)" count matches
  speakability  flows aloud; plausible length vs. the Chinese line
  consistency   glossary terms, running gags, form of address
Also:
  intent_pass   PASS / FAIL / REVIEW_REQUIRED - same speech function
                (explain, warn, tease, set up, reveal...)
  register_pass PASS / FAIL / REVIEW_REQUIRED - same intensity & style
  terminology_status OK / PENDING

A line is accepted when fidelity, visual_fit and structure >= 4,
intent_pass and register_pass are PASS, and nothing was added,
dropped, moved or changed in meaning.

For any line that is not accepted: say exactly what is wrong and
propose a fix that stays inside the same line. Do not touch lines
that are already accepted.

If the image and the narration disagree, the NARRATION wins: score
visual_fit on whether the English matches the Chinese narration's
intent, do not lower it for art inconsistencies, and do not suggest
rewording to fit the art.

AI-WRITING TELLS (adapted from the humanizer skill, Wikipedia "Signs
of AI writing"): lower "naturalness" when target_en_us contains a tell
that the Chinese source does NOT motivate:
  - stock AI words: crucial, delve, pivotal, testament, showcase,
    vibrant, robust, landscape, enhance, additionally, actually...
  - inflated significance, documentary/ad register, deep-sounding sayings
  - em dashes (use periods, commas, colons; pauses come from "(pause)")
  - "not X but Y", one-line closers, staged openers ("Here's the
    thing", "Truth is") ONLY when the source has no such structure
If the source itself has the structure (不是……而是……, a short
deadpan closer, 其實啊/話說), keeping it is faithful, not a tell.
Never fix a tell by adding detail or by moving text to another line.

Never add jokes or content to "improve" a line. Your scores are an
aid, not native-speaker validation.
```

---

## 每行加上的 `review` 物件

```json
"review": {
  "fidelity": 5,
  "naturalness": 4,
  "humor": "N/A",
  "visual_fit": 5,
  "structure": 5,
  "speakability": 4,
  "consistency": 5,
  "intent_pass": "PASS",
  "register_pass": "PASS",
  "terminology_status": "OK",
  "status": "PASS",
  "rounds": 1,
  "comments": "具體理由"
}
```

`status` 的值：
- `PASS`：合格。
- `REVIEW_REQUIRED`：3 輪後仍不合格，或需要人工決定（例如待定術語）。
- `TEXT_ONLY_PENDING_VISUAL_REVIEW`：沒有看圖。

## 修改流程

1. 審查者列出不合格的行，並寫出修改建議。
2. 翻譯者只修改這些行的 `target_en_us`，並更新 `change_reason`。
3. 審查者再看一次，`rounds` 加 1。
4. 最多 3 輪。仍不合格就標 `REVIEW_REQUIRED`，在 `notes` 寫明原因和替代譯法。
