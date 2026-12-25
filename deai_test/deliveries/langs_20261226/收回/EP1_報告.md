# EP1 外語稿報告（2026-12-26）

- 句數 205，中文照送出檔一字不差。
- 中文有改的格 16 格：track_en／track_ja／track_de 留空，等新預算再補（en 和三種字幕已填）。

## 各欄改動數

| 欄位 | 重譯（中文有改） | 去 AI 腔／潤稿 | 合計 |
|---|---|---|---|
| en（正式英文配音稿） | 7 | 62 | 69 |
| track_en（國際版英文音軌） | 0 | 55 | 55 |
| track_ja（國際版日文音軌） | 0 | 17 | 17 |
| track_de（國際版德文音軌） | 0 | 8 | 8 |
| sub_ja（日文字幕） | 7 | 7 | 14 |
| sub_de（德文字幕） | 7 | 49 | 56 |
| sub_es（西文字幕） | 7 | 77 | 84 |

合計 303 處，逐條見 `EP1_改動清單.csv`（語言、id、舊、新、理由）。

## 去 AI 腔檢查（改前 → 改後）

- en：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）
- track_en：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）
- track_ja：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）
- track_de：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）
- sub_ja：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS
- sub_de：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）
- sub_es：tic_hits ≤ 999 PASS；tic_over_quota = 0 PASS（改前 FAIL）；repeat_over = 0 PASS（改前 FAIL）；cross = 0 PASS；pause_short_ratio ≤ 60% PASS；opener_ratio ≤ 10% PASS（改前 FAIL）

## 拆句規則

- 舊音軌稿一格一列，這次照中文句子拆開。拆開的句子用空格（日文不加）接回去，和舊稿一字不差（舊稿的換行當成空格）。
- 字幕欄：同一句中文的幾條字幕用空格接成一行，分段照舊字幕。

## 中文有改、音軌留空的格

- EP1R-06-06r、EP1R-06-11d、EP1R-09-02d、EP1R-09-10、EP1R-09-15、EP1R-10-04、EP1R-10-05、EP1R-11-05d、EP1R-12-16、ce76e78、EP1R-13-06f、EP1R-14-03、EP1R-14-16、EP1R-15-02、EP1R-17-07、EP1R-17-12

## 審稿狀態

- 去 AI 腔：每欄都過 deai_check（超額度 0、集內重複 0、跨集 0、句首連接詞 ≤10%），改句都另派通順審稿看過。
- 重譯的句子（中文有改）：另派英、日、德、西母語審稿各看一次，意見已套用。
- **Codex 審查：尚未完成**。送 Codex 的指令被自動模式擋下，等使用者批准後補送；若 Codex 有意見，會另給一份「補充改動清單」，只動被點名的句子。
- 字幕欄若要還原成一條條字幕：分段處就是原本的 cue 邊界（日文以空格分）。
