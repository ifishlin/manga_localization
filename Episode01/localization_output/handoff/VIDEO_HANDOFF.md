# 交接：英文配音版影片＋日文、德文字幕

**負責：stickman_pipeline**（產生英文 TTS、剪輯英文版、匯出時間軸）。
**由 manga_localization 那邊接手**：用 stickman 匯出的時間軸產生字幕檔，並做檢查。
2026-12-06 由 manga_localization 交付。這份文件說明多語言版本要怎麼和影片搭配。

## 0. 中文版本：已確認一致（2026-12-06 更新）

stickman 用 studio 正在使用的逐格旁白（`studio/data/how_to_survive_history/EP1` 的 core.cells → narration）核對過了：
`dialogue_zh.csv` 的 184 格全部相同，所有已採用的中文配音 take 也都對得上。
**我們翻譯的 204 行就是已配音的版本（選項 A），不用重翻。**

之前的 `source_version_diff.csv` 和 `line_to_voice_map.csv` 拿來比對的是 studio 已經不用的舊檔（`polish.json` / `voice.json`），**已作廢，請忽略**。

## 目前進度（stickman 回報，2026-12-06）

| 項目 | 狀態 |
|---|---|
| 英文 TTS | ✅ 已完成（使用者同意）：ElevenLabs「Chris - Dry Sarcastic Sardonic Straight」，eleven_v4，**每格一個音檔**（184 格），花了 9,263 點 |
| 英文旁白匯入 studio | ✅ `narration_en.json`，204 行，保留 line_id |
| 英文版影片 | ✅ `final_en_20261206_173621.mp4`，24.9 分鐘，放在桌面的「成片英文」資料夾。**畫面上燒了英文字幕**，沒有音效 |
| `timing_en.csv` | ⏳ 等使用者同意後製作：每格的邊界來自 render job，標 VERIFIED；一格有多句時，用靜音偵測切開，標 ESTIMATED；fps 25 |
| 不燒字幕的英文版 | ❓ 待使用者決定（見第 1 節） |

## 1. 整體搭配方式

- **英文版影片**：畫面完全不變（圖片裡沒有文字），中文配音換成英文配音。每格的長度配合英文配音延長（情況 A，使用者 2026-12-06 決定）。
- **其他語言不配音**：同一支英文配音影片，加上日文、德文字幕軌。字幕要在對應的英文旁白開始唸時出現。
- **YouTube**：上傳一支英文版影片，再分別上傳 `ja-JP.srt`、`de-DE.srt` 兩條字幕軌。不要把字幕燒進畫面，讓觀眾自己切換語言。
- **目前的英文版畫面上燒了英文字幕。** 這樣的話，日文或德文字幕軌會跟英文字疊在一起，而且使用者先前選過「英文配音版不附英文字幕」。要搭配多語字幕，需要**另外輸出一版沒有燒字幕的英文版**。要不要這樣做，由使用者決定。

## 2. stickman 要做的事

1. ~~確定中文版本~~：已確認一致。
2. ~~產生英文 TTS~~：已完成，每格一個音檔。之後改稿時，**重配改到的那句所在的整格**，並維持同一個 voice 和設定。
3. ~~剪英文版~~：已完成。待決定：要不要輸出不燒字幕的版本。
4. **匯出每句的時間軸**，存成 `localization_en/timing_en.csv`：

   ```csv
   line_id,start_ms,end_ms,status
   001-01,0,8420,VERIFIED
   002-01,8900,12100,VERIFIED
   ```

   - `line_id` 用本資料夾的編號（001-01…），不要用 voice id。
   - 時間是**這句英文旁白在最終英文影片裡實際開始和結束的毫秒數**，不是整格畫面的長度。
   - 從最終剪輯算出來的就標 `VERIFIED`；用推算的（例如用格的開始時間加上音檔長度）標 `ESTIMATED`。**不能編造時間。**
   - 沒有旁白的格不用列。
   - 另外提供影片的 **fps**、**總長度（毫秒）** 和**版本名稱**，例如寫在 `timing_en.json` 或直接告訴接手的人。

## 3. 產生字幕檔（manga_localization 接手，或照下列指令自己跑）

工具在 `~/.claude/skills/narration-localization/tools/`，素材在 `/Volumes/Fish/personal/manga_localization/Episode01/`：

```bash
T=~/.claude/skills/narration-localization/tools; EP=/Volumes/Fish/personal/manga_localization/Episode01
python3 $T/build_subtitle_master.py $EP --timing <path>/timing_en.csv --audio-confirmed   # 確認錄音內容和稿子一致時才加 --audio-confirmed
python3 $T/assemble_subtitles.py   $EP --fps <fps>
python3 $T/validate_subtitles.py   $EP --fps <fps> --video-ms <影片總毫秒>
```

- 產生的檔案在 `$EP/localization_output/subtitles/`：`ja-JP.srt/.vtt`、`de-DE.srt/.vtt`。時間軸是 ESTIMATED 的話，檔名會帶 `.ESTIMATED`。
- 一行旁白如果拆成好幾則字幕，程式會依字數比例分配這行的時間，並保證字幕之間至少間隔 2 幀。
- 驗證項目：重疊、最短和最長顯示時間、讀速（日文每秒 4 字、德文每秒 17 字）、超出影片長度。有錯誤就回報 manga_localization 修改字幕文字，**不要手改 SRT**。
- 已知要特別注意的地方：
  - 日文 160（石頭眨眼、甲龍醒了）的字很密，要確保顯示時間夠長。
  - 079、128、035 的讀速偏高。
  - 145–149 是開場重播，字幕和 001–005 相同。

## 4. 播放檢查（最後一步）

用播放器載入英文影片和兩條字幕，抽查以下幾點：

- 開場 001–006
- 有（停）後揭曉的地方：011、013、024、026、061 等
- 開場重播 145–149
- 結尾 180–184

確認笑點不會提早出現、字幕和聲音對得上。

## 5. 之後要改稿時

不管是中文改了，還是英文改了，都用 `localization-revisions` skill，以快照 v1 為基準，只重做受影響的行：

- 只改了英文說法：字幕不用重翻，只要用新的時間軸重新產生 SRT。
- 中文改了：重翻那幾行的英文和字幕，並只重配那幾句。

改完把新的 `timing_en.csv` 交回來，重跑第 3 節的指令。

## 本資料夾的相關檔案

| 檔案 | 用途 |
|---|---|
| `narration_en.txt` / `narration_en.csv` | 英文配音稿（TTS 用） |
| `narration_en_by_cell.csv` | line_id ↔ cell 對照 |
| `line_to_voice_map.csv`、`source_version_diff.csv` | **已作廢**（比對的是舊檔），請忽略 |
| `subtitles/` | 日文、德文字幕文字草稿與審查紀錄 |
| `VIDEO_HANDOFF.md` | 本文件 |
