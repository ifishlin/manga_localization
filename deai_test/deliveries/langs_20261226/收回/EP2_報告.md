# EP2 外語稿報告（2026-12-26）

- 句數 207，中文照送出檔一字不差。
- 中文有改的格 11 格：track_en／track_ja／track_de 留空，等新預算再補（en 和三種字幕已填）。

## 各欄改動數

| 欄位 | 重譯（中文有改） | 去 AI 腔／潤稿 | 合計 |
|---|---|---|---|
| en（正式英文配音稿） | 6 | 44 | 50 |
| track_en（國際版英文音軌） | 0 | 36 | 36 |
| track_ja（國際版日文音軌） | 0 | 11 | 11 |
| track_de（國際版德文音軌） | 0 | 4 | 4 |
| sub_ja（日文字幕） | 6 | 8 | 14 |
| sub_de（德文字幕） | 6 | 40 | 46 |
| sub_es（西文字幕） | 6 | 45 | 51 |

合計 212 處，逐條見 `EP2_改動清單.csv`（語言、id、舊、新、理由）。

## 去 AI 腔檢查（改前 → 改後）

- en：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）
- track_en：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）
- track_ja：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS
- track_de：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS
- sub_ja：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS
- sub_de：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）
- sub_es：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）

## 拆句規則

- 舊音軌稿一格一列，這次照中文句子拆開。拆開的句子用空格（日文不加）接回去，和舊稿一字不差（舊稿的換行當成空格）。
- 字幕欄：同一句中文的幾條字幕用空格接成一行，分段照舊字幕。

## 中文有改、音軌留空的格

- S00-4、S02-6、S04-3、S07-9、S08-1、S11-1、c112af3、S12-1、S12-2、S13-16、S15-1

## 審稿狀態

- 去 AI 腔：每欄都過 deai_check（超額度 0、集內重複 0、跨集 0、句首連接詞 ≤10%），改句都另派通順審稿看過。
- 重譯的句子（中文有改）：另派英、日、德、西母語審稿各看一次，意見已套用。
- **Codex 審查：尚未完成**。送 Codex 的指令被自動模式擋下，等使用者批准後補送；若 Codex 有意見，會另給一份「補充改動清單」，只動被點名的句子。
- 字幕欄若要還原成一條條字幕：分段處就是原本的 cue 邊界（日文以空格分）。
