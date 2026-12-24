# 漫畫／動畫旁白在地化系統

> **2026-12-06 起，正本是 skill `~/.claude/skills/narration-localization/`**（加上 `SKILL.md`、`prompts/03–04` 子代理範本、`templates/`）。本資料夾是開發時的原始版本，要改規則或程式，請改 skill 那份。

把繁體中文旁白翻成美式英文配音稿的標準流程。這套系統每集都能重複使用，不需要訓練模型、不需要 API 金鑰，也不用另外安裝套件；翻譯和審查由 Claude 進行，程式只負責整理資料和檢查。

## 檔案

```text
system/
  README.md                  本檔：怎麼跑一集
  TRANSLATION_RULES.md       翻譯規則（系列共用），含待決定事項 D1–D5
  SOURCES.md                 參考來源與查閱紀錄（研究、Netflix 指南）
  prompts/
    01_translate_batch.md    批次翻譯提示詞（初譯 + 美式口語化）＋輸出 JSON 格式
    02_review_batch.md       獨立審查提示詞＋評分欄位
  tools/                     Python 3 標準函式庫，免安裝
    prepare_episode.py       檢查素材、編 line_id、分批
    assemble_outputs.py      合併批次結果 → 交付檔
    validate_localization.py 結構驗證 → validation_report.md
    loc_common.py            共用函式
```

素材格式見上一層的 `INPUT_FORMAT.md`。

## 跑一集的步驟

以 `Episode01` 為例，指令都在 `manga_localization/` 目錄下執行。

| 步驟 | 誰做 | 做什麼 |
|---|---|---|
| 1. 準備 | 程式 | `python3 system/tools/prepare_episode.py Episode01`。產出 `input_manifest.csv`、`batches/batch_NN.json`、`prepare_report.md`。有 Problems 時先修正素材 |
| 2. 通讀 | Claude | 讀完整集中文、`notes.md`、術語表、`TRANSLATION_RULES.md`；把待定術語列出來問使用者 |
| 2b. 用語表 | Claude | 寫 `localization_output/episode_style_sheet.md`：固定用語、單位換算、跨段落伏筆的鎖定譯法。多個翻譯者分段平行翻譯時，靠它維持一致 |
| 3. 翻譯 | Claude（可分 3–4 個子代理平行，各負責一段劇情） | 每批照 `prompts/01_translate_batch.md` 處理：**實際打開該批的圖片**，寫出 `work/batch_NN.result.json`。全部交件後，先核對跨段落伏筆再送審 |
| 4. 審查 | Claude（子代理） | 每批照 `prompts/02_review_batch.md` 獨立審查。審查者把結果寫到 `work/review_NN.json`，**不改譯文**；再用 `python3 system/tools/merge_reviews.py Episode01` 合併進結果檔。不合格的行修改後再審，最多 3 輪 |
| 5. 組裝 | 程式 | `python3 system/tools/assemble_outputs.py Episode01`（試譯時加 `--partial`） |
| 6. 驗證 | 程式 | `python3 system/tools/validate_localization.py Episode01 --ratio 0`（試譯時加 `--partial`；本系列畫面配合英文配音長度，所以用 `--ratio 0` 關掉長度警告）。有 ERROR 就修正第 3 步的結果，再回到第 5 步 |
| 7. 交付 | Claude | 回報 `validation_report.md` 的結果、需要人工審查的行、待決定事項 |

### 試譯和正式版分開

- `--partial` 的輸出寫到 `localization_output/trial/`，不會覆蓋正式檔。
- 沒加 `--partial` 時，只要還有任何一行沒翻，`assemble_outputs.py` 就會拒絕組裝。

### TTS 稿的停頓

`assemble_outputs.py --pause-style` 決定 `narration_en.txt` 裡的 `(pause)` 怎麼呈現：

- `break`（預設）：`<break time="0.8s" />`，ElevenLabs 支援這個標記；秒數用 `--break-seconds` 調整。
- `keep`：保留 `(pause)`。
- `strip`：拿掉。

`narration_en.csv` 一律保留 `(pause)`。

## 輸出（`EpisodeXX/localization_output/`）

| 檔案 | 用途 |
|---|---|
| `input_manifest.csv` | 每行的 `shot_id`、`line_id`、圖片、場景、原始列號 |
| `batches/` | 每批要翻的行和前後文 |
| `work/` | 每批的翻譯和審查結果（JSON） |
| `narration_en.csv` | **主交付檔**：原始欄位＋`shot_id`、`line_id`、`target_en_us` |
| `narration_en.txt` | 給 TTS 的純英文稿，一行對一個 `line_id`，不含任何備註 |
| `localization_review.csv` | 初譯、定稿、評分、修改理由、狀態、是否看過圖、估計長度 |
| `glossary.csv` | 術語表＋狀態（confirmed／pending） |
| `validation_report.md` | 驗證結果、錯誤、警告、需要人工審查的行 |

## 這套系統做不到的事

- 程式只能檢查結構（ID、行數、順序、停頓數量、術語是否出現）。意思、語氣、笑點要靠審查輪。
- Claude 的自我審查不等於美國母語者的驗證。
- 沒有音檔之前，配音長度只是估算。
