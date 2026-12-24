# 參考來源與查閱紀錄

查閱日期：2026-12-06。本檔記錄翻譯系統依據的每一份外部資料，包括實際讀到哪些內容、從中採用了什麼。沒有讀到的內容會明確標示。

---

## A. Multimodal Manga Translation（Lippmann et al., COLING 2025）

- Repo：https://github.com/plippmann/multimodal-manga-translation
- 論文：https://aclanthology.org/2025.coling-main.232/ ／ https://arxiv.org/abs/2411.02589

**實際讀過**：`README.md`、`translation.py`（約 4,000 行，含全部 Translator 類別與 `PROMPT_LIBRARY`）、`full_pipeline_evaluation.ipynb` 的設定區塊。
**沒有讀過**：論文全文 PDF。`api_handler.py`、`text_extraction.py`、`compression.py` 只確認了用途，沒有逐行讀；這些是 OCR、文字框偵測和長上下文壓縮，本專案用不到。

### 研究做法 → 本專案採用方式

| 研究中的做法（程式出處） | 本專案的對應 |
|---|---|
| 每行加上編號再送出：`line_format = "Line {}: {};"`，編號對應頁面上的對話框編號（VIS-NUM） | 每行用固定 `line_id`（如 `054-02`）送出，對應圖片 `images/054.png` |
| 頁面圖片和該頁台詞一起送出（PBP-VIS，`CustomQueryLineFormatGPT4TranslatorJSON`） | 每批送出該批分鏡的圖片和台詞 |
| 前一頁、後一頁當上下文，只輸出焦點頁的翻譯（`ThreePageContextTranslatorJSON`） | 每批附上前後各 3 行作為「僅供參考、不翻譯」的上下文 |
| 輸出 JSON：每行含 `line`、`translation`、`reasoning`，`reasoning` 必須說明畫面如何影響譯法（`PROMPT_LIBRARY[36]`） | 每行輸出 `source_zh`、`draft_en`、`target_en_us`、`image_reasoning` |
| 回傳行數 ≠ 送出行數就重試，上限 `RETRY_LIMIT = 10` | `validate_localization.py` 檢查 ID 一一對應；不符就重做該批 |
| 第二次呼叫重新評估譯文（`SelfRankingGPT4TranslatorJSON`） | 獨立的審查輪（`prompts/02_review_batch.md`），最多 3 輪 |

**不採用**：OCR、文字框偵測、GPU、OpenMantra／Love Hina 資料集、BLEU／COMET 評分、GPT-4 API。

**限制**：研究結果來自日→英、日→波蘭文漫畫的實驗，不能據此宣稱本系統在中→英科普動畫上一定比較好。

---

## B. Netflix Partner Help Center

全部是公開頁面。本專案只借用其中的專業原則，不代表取得 Netflix 認證，也不照搬它的交付格式。

| 代號 | 文件 | 讀取狀態 |
|---|---|---|
| N1 | [Dubbing Creative Guidelines – Films & Series (English)](https://partnerhelp.netflixstudios.com/hc/en-us/articles/11220839130771-Dubbing-Creative-Guidelines-Films-Series-English) | ✅ 全文 |
| N2 | [Dubbing Guiding Principles (English)](https://partnerhelp.netflixstudios.com/hc/en-us/articles/10374313428243-Guiding-Principles-English) | ✅ 全文；頁內連結的 Google Doc（Films & Series 細則、Dialect Strategy）**未讀** |
| N3 | [English (USA) Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) | ⚠️ 前 64%（I.1–II.17）逐字讀過；II.18 以後（Repetitions、Songs、Titles、Special instructions）只有摘要 |
| N4 | [Timed Text Style Guide: General Requirements](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) | ✅ 全文 |
| N5 | [Subtitle Timing Guidelines](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines) | ✅ 全文 |
| N6 | [Timed Text Style Guides 索引](https://partnerhelp.netflixstudios.com/hc/en-us/sections/22463232153235-Timed-Text-Style-Guides) | ✅ 第 1 頁（到 Icelandic）；第 2 頁**未讀** |
| N7 | [Subtitle Templates](https://partnerhelp.netflixstudios.com/hc/en-us/articles/219375728-Timed-Text-Style-Guide-Subtitle-Templates) | ✅ 全文 |

### 從 N1、N2 採用的配音翻譯原則

- 原始意圖優先於同步：完美對嘴是一直要追求的目標，但「The original intent of the dialogue is our priority.」（N1）
- 口語只在內容需要時使用；若原文的語言本來就不是日常口語，則不改成口語（N1）。
- 粗話：照原意忠實翻譯，不軟化也不審查；原文沒有暗示的粗俗，不要加進去（N1）。
- 專業詞彙要「extensively」查證（N1）。
- 改編的對白必須：尊重原作意圖、適當地處理重要的文化指涉、在目標語言中聽起來自然（N2）。
- 旁白／非劇情類配音不需要對嘴，但要服務觀眾體驗，不只是「delivering the translation」（N2）。
- 導演應記錄被改寫的台詞，供事後檢討（N2）→ 本專案對應 `localization_review.csv` 的 `change_reason` 欄。
- 第 1 集的成果用來定調後續各集（N2）→ 本專案 Episode01 的定案譯法寫入術語表，後續集數沿用。

### N3–N7 的字幕規則

只在之後製作字幕時使用，**不套用到旁白稿**。數值整理在 `TRANSLATION_RULES.md` 第 8 節。

### Netflix 文件之間互相矛盾的地方（做字幕時要決定採用哪個）

- 最短字幕時長：N4、N7 寫 5/6 秒；N5 寫「20 frames (or 4/5 sec)」。
- 數字寫成英文單字的範圍：N3 寫 0–10；N7 寫 1–10。
- 讀速：N3 是成人 20 cps、兒童 17 cps；N7 英文翻譯模板是成人 17 cps、兒童 15 cps。

---

## C. 其他（主規格第 2.2 節列出，本次沒有讀）

- Target Market Localizer、CineFoundry screenwriting skill、Comic Translate：主規格只要求借用其中「口語化、忠實」的原則，這些原則已經被 N1、N2 和主規格涵蓋，所以這次沒有讀。之後若有需要再補。
- `american-animation-localizer` skill：本機沒有安裝。
