# 交接：EP2 英文配音版影片＋日文、德文、西文字幕（v1，2026-12-21；v2 2026-12-22 補記）

> **v3（2026-12-22）**：新成片 `render/final_en_20261222_032617.mp4`（1,171,880 ms，fps 25），時間軸 `subtitles/timing_en_final_en_20261222_032617.csv`，
> 三語 SRT/VTT 已依這版重出。下面 v1 的影片與時間軸路徑已過時，其餘步驟不變。
> **v2（2026-12-22）**：S02-2、S02-3、S13-8 三格英文改了，重配、重新壓片後才有新的 SRT/VTT（已於 v3 完成）。

- **影片**：`~/Desktop/成片英文/EP2_final_en_20261221_135404.mp4`（片長 1,162,480 ms，fps 25）。
- **字幕軌**：`subtitles/ja-JP.srt`、`subtitles/de-DE.srt`、`subtitles/es-419.srt`（同名 .vtt 亦可）。上傳到 YouTube 當字幕軌，不燒進畫面。
- 時間軸來源：render `studio/data/how_to_survive_history/EP2/render/final_en_20261221_135404.json`（每格長度）＋英文 SRT
  `~/Desktop/成片英文/EP2_final_en_20261221_135404.en.srt`（一格多句的切點）。換算結果 `subtitles/timing_en_final_20261221_135404.csv`。
- **重新壓片時**：只要格長或順序變了，字幕就要用新 render 重算時間軸，再跑：

```bash
T=~/.claude/skills/narration-localization/tools; EP=/Volumes/Fish/personal/manga_localization/Episode02
python3 $T/build_subtitle_master.py $EP --timing <timing_en.csv> --audio-confirmed
python3 $T/assemble_subtitles.py   $EP --fps 25
python3 $T/validate_subtitles.py   $EP --fps 25 --video-ms <片長毫秒>
```

- 有錯誤就回報 manga_localization 改字幕文字，**不要手改 SRT**。
- 播放抽查：開場 001–004、（停）後揭曉（014、024、054、077、082、100、112、116、121、151）、片尾彩蛋（片尾名單之後）。
- 之後中文或英文改稿：用 `localization-revisions` skill，以快照 v1 為基準只重做受影響的行。
