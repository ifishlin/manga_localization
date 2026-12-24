# EP2（Chicxulub 小行星）在地化成果：英文配音稿＋多語言字幕

## v3（2026-12-22，新成片時間軸＋三語 SRT/VTT，請以這版為準）

- 成片 `final_en_20261222_032617`（片長 1,171,880 ms，fps 25；格子加總 1,156.08 s，之後是片尾名單，片尾彩蛋 c1bb824 對齊片尾名單後的第一則英文字幕 1,163.40 s）。
- 時間軸 `subtitles/timing_en_final_en_20261222_032617.csv`（209 句，VERIFIED）：每格起訖取 render json 的格長，一格多句時切點用英文 SRT（Whisper 對齊）的字位置換算；
  同一方法套回 v1 的成片可一字不差重現 v1 的時間軸（208 句 0 差異），而且 152 格的英文 SRT 字詞和配音稿逐格比對全部一致。
- 每則字幕都在自己那一格內（不跨換畫面），和英文旁白同時出現。
- 實際時間軸下 es-419 130-03 兩則超讀速（20.5 cps）已縮短並再審；其餘文字同 v2。驗證 0 錯誤、3 個預估讀速警告（ja 041、136，v1 就有）。
- 輸出：`subtitles/ja-JP.srt/.vtt`、`de-DE.srt/.vtt`、`es-419.srt/.vtt`（ja 322、de 325、es 318 則）。

## v2（2026-12-22，中文改三格後的改版）

使用者改了三格中文（S02-2、S02-3、S13-8），依 localization-revisions 流程只重做受影響的部分，其他 206 句英文、所有其他字幕一字未動（審查紀錄沿用 v1）。

- **英文配音稿：改 3 句，要重配這三格**（每格一個音檔：S02-2 整格、S02-3、S13-8 整格）。
  | 格 | 行 | 英文 |
  |---|---|---|
  | S02-2 | 016-01 | Actually, it's an asteroid called Chicxulub. In Mayan, some say the name means "the devil's tail." |
  | S02-3 | 017-01 | And it's going to come in at an angle from the northeast and slam into a shallow sea. Today, that's the Yucatan Peninsula in Mexico. |
  | S13-8 | 130-03（新句，接在 130-02 之後） | Plants can't grow. The plant-eating dinosaurs starve first, and then the meat-eaters run out of food too. |
  - 016-01 的發音提示句 "You say it cheek-shoo-loob." 已拿掉（新中文沒有「念作」）。TTS 若唸錯 Chicxulub，只在 TTS 輸入用 cheek-shoo-loob 代替，稿子不改。
  - 全集 209 句（v1 208 句）。獨立審查 3 句 PASS、母語語感檢查 0 則。每格對照 `narration_en_per_cell.csv`、`narration_en_by_cell.csv` 已更新。
- **字幕**：三語只重翻 016-01、017-01、130-03（各 6 則；016-01 和 130-03 都拆成兩則）。審查：ja 6 PASS、de 6 PASS、es 5 PASS＋1 REVISE 已採用（017-01.1 bajar→caer）。母語檢查 ja 0、de 0、es 1（同上一項）。
  現在 ja-JP 322 則、de-DE 325 則、es-419 318 則。
- **時間軸：PENDING，這版沒有 SRT/VTT。** 三格重配後片長和之後所有格的時間都會變，v1 的 `timing_en_final_20261221_135404.csv` 已失效。
  請重新壓片後給新的 render json ＋ 英文 SRT，我會重算時間軸、重出三語 SRT/VTT（v3）。v1 的 SRT/VTT 備份在 `subtitles/backup_srt_v1_timing_20261221/`，**不要配新音檔用**。
- 1.25 倍版（`fit125/EP2_fit125.csv`）這三格也過時了，但上限要看新中文配音的格長，拿到後再縮。

## v1（2026-12-21，第一次交付）

- **英文配音稿**：151 格、208 句，Zhao 聲音已配完並壓成英文成片 `final_en_20261221_135404`。
  翻譯 4 個子代理平行、審查 4＋2 輪（含使用者決定的 Rocky 改名、母語語感 13 則採用 11 則）。208 句全部 PASS。
  - 甲龍「石頭」英文名 **Rocky**（使用者 12-21 定）；c48bb30 中文已改「石頭五公噸重」，英文 "five tons"（使用者指示）。
  - 每格一段英文：`narration_en_per_cell.csv`（151 格；S00-5 無旁白不列）；每句：`narration_en_by_cell.csv`、`narration_en.csv`。
- **字幕**：ja-JP 319 則、de-DE 322 則、es-419 315 則，都從中文直接翻，審查、母語語感檢查都做了。
  - 讀速依使用者決定放寬（`subtitles/rules_override.json`）：日文每秒 6 字、德西文每秒 20 字元。
  - 時間軸：英文成片 `final_en_20261221_135404`，`subtitles/timing_en_final_20261221_135404.csv`（208 句，VERIFIED）。
    每格起訖取 render job 的格長，片尾彩蛋（c1bb824）對齊片尾名單後的第一則英文字幕；
    一格多句時，切點用英文 SRT（Whisper 對齊）的字位置換算。英文 SRT 的字和配音稿逐格比對，151 格全部一致。
  - 實際時間軸下讀速超標的 41 則已壓縮／拆分／合併，改過的再送一輪審查。驗證 0 錯誤（fps 25，片長 1,162,480 ms）。
- 輸出：`subtitles/ja-JP.srt/.vtt`、`de-DE.srt/.vtt`、`es-419.srt/.vtt`。

## 原文疑點（照原文翻，只回報）

- 019 寫「袋子」，065、078 寫「背包」。
- 059-03 說只剩「一圈環狀的山」，060-01 卻說那就是「坑中間的小山」。
- 016-02 拿十公里「寬」和聖母峰「高」比。
