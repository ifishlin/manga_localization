# manga_localization

恐龍科普漫畫動畫的旁白在地化工作區：中文旁白 → 英文配音稿、ja-JP／de-DE／es-419 字幕、以及「中文長度」的日文、德文配音稿。

流程與規則的正本在 skill `narration-localization`（另一個 repo：`claude-localization-skills`，裝在 `~/.claude/skills/`）。`system/` 是最早的開發版，已不再更新。

## 結構

| 路徑 | 內容 |
|---|---|
| `Episode01/`, `Episode02/` | `dialogue_zh.csv`（中文原稿）、`glossary.csv`、`image_map.csv`、`notes.md` |
| `Episode0X/images/` | 原始圖片，**不進版控**（各約 200 MB，使用者自存） |
| `Episode0X/localization_output/` | 交付物：`narration_en.csv`、`subtitles/`、`handoff/`、`revisions/`（交付快照）、`fit125/`、`dub_ja/`、`dub_de/` |
| `Episode0X/localization_output/dub_xx/fit_en_work_snapshot/` | `fit_en_work/EPx_xx/` 文字檔的鏡像（script.csv、budget.csv、backcheck.md、codex_changes…）；音檔不鏡像 |
| `codex_requests.log` | 每一次 Codex 請求的紀錄 |
| `*_codex.md`, `netflix_guidelines_integration.md`, `INPUT_FORMAT.md` | 最初的規格文件 |

## 不進版控

`Episode*/images/`、`.claude/settings.local.json`、音訊影片。交付用的 stickman_pipeline 資料夾是另一個 repo，由 stickman 管。
