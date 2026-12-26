# EP1 外語稿報告（2026-12-26）

- 句數 205，中文照送出檔一字不差。
- 中文有改的格 16 格：track_en／track_ja／track_de 已於 2026-12-26 照新預算補上（見下方「補 27 格音軌」）。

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

## 補 27 格音軌（2026-12-26，本集 16 格）

- 預算：`27格_新預算.csv`，每格合計壓在上限的 90% 以內（英文算字數、日文德文算字元，含標點，不含 (pause)）。
- track_en 來源：直接用 en 一字不差 7 列（可共用配音）；沿用舊音軌稿（中文意思沒變、放得進）5 列；新寫或改寫 7 列。
- track_ja／track_de：舊音軌稿放得進且中文意思沒變的照舊，其餘照字幕濃縮或新寫；多列的格照中文句子拆列。
- 檢查：格數、(pause) 數量、≤90% 預算全過；三欄各自重跑去 AI 腔檢查（超額度 0、集內重複 0、跨集 0、句首連接詞 ≤10%）全 PASS；英、日、德母語審稿各一輪，意見已套用（英 4、日 4、德 7 條）。
- 日文讀音：「一匹」「一本」「博士（EP1）」照既定政策保留寫法（いっぴき／いっぽん／はかせ 為一般讀法，EP1 博士 Whisper 實測通過）；EP2 用「はかせ」。
- 改動清單：這 27 格的音軌列在 `EP1_改動清單.csv` 末尾，理由開頭「中文有改、整格重配」；舊稿欄放整格舊音軌（第 #1 列）。

| 格 | track_en 字數/上限 | track_ja 字元/上限 | track_de 字元/上限 |
|---|---|---|---|
| EP1R-06-06r | 27/27 | 49/50 | 126/127 |
| EP1R-06-11d | 11/12 | 29/32 | 70/82 |
| EP1R-09-02d | 15/22 | 32/47 | 108/119 |
| EP1R-09-10 | 25/25 | 42/44 | 110/113 |
| EP1R-09-15 | 22/22 | 38/40 | 93/101 |
| EP1R-10-04 | 12/13 | 18/21 | 50/54 |
| EP1R-10-05 | 30/32 | 58/61 | 145/157 |
| EP1R-11-05d | 15/15 | 37/39 | 83/98 |
| EP1R-12-16 | 33/34 | 69/69 | 174/177 |
| ce76e78 | 21/26 | 40/44 | 104/113 |
| EP1R-13-06f | 16/16 | 30/35 | 83/90 |
| EP1R-14-03 | 18/22 | 32/32 | 80/84 |
| EP1R-14-16 | 28/30 | 55/59 | 139/151 |
| EP1R-15-02 | 25/26 | 45/49 | 90/124 |
| EP1R-17-07 | 20/21 | 38/42 | 92/109 |
| EP1R-17-12 | 18/18 | 28/29 | 68/75 |

- 另改 1 處已交付的列：EP1R-12-18d track_en 句尾「said:」去掉，否則接不上 ce76e78 的「noticed something:」。這格要一併重配。

- Codex 審查：英、日、德、西四種語言都已審，見下面各段。

## Codex 定稿審查（英文，2026-12-26）

- 送審範圍：正式英文配音稿 en 與國際版英文音軌 track_en 所有改過的列（含 27 格補稿），共 144 項。
- Codex 回報 22 條：WRONG 8、LOSS 5、UNNATURAL 9。其中 12-18d「said:」那條在送審前已經修掉，不用動；其餘 21 條全部採用（WRONG／LOSS 照規則一律改；UNNATURAL 逐條看過，都同意），實際改 22 列：en 5 列、track_en 17 列。
- 改法有兩處沒照 Codex 的建議字句：09-10b 不用「Right now」（本集口頭禪額度已滿），改成「Now it's staring you dead in the eye.」；三列（c47d2a5、06-05d、c0a31e6）照 Codex 意思改，但另外縮短，確保音軌不比原稿長。
- 改完重跑：去 AI 腔檢查 en、track_en 都 PASS；27 格預算（09-15、11-05d、ce76e78）仍在 90% 以內；其他音軌列都不比原稿長；(pause) 數量不變。
- 改後有 3 列 track_en 變成跟 en 一字不差（04-N05、09-08、18-N02），可共用配音。
- 這 22 列列在 `EP1_補充改動清單_codex.csv`（也已附加到 `EP1_改動清單.csv` 末尾，理由開頭「Codex 定稿審查 2026-12-26」）。

## Codex 定稿審查（日文，2026-12-26）

- 送審範圍：日文字幕 sub_ja 與國際版日文音軌 track_ja 所有改過的列（含 27 格補稿），共 50 項。
- Codex 回報 20 條：WRONG 6、LOSS 8、UNNATURAL 5、TTS 1，全部採用，實際改 20 列：sub_ja 2 列、track_ja 18 列。
- 幾處沒照 Codex 的建議字句，原因是去 AI 腔額度或長度：12-24「撐不住」用「耐えられない」（「もたない」本集已重複 3 次）；17-14d 用「続いて」（「そして」已達額度）；15-02、06-06r、09-15 照意思改但縮短，壓在 27 格預算 90% 以內；17-05 尾錘寫成「尾のこん棒」並縮短，不比原稿長。
- 改完重跑：去 AI 腔檢查 sub_ja、track_ja 都 PASS；27 格預算（06-06r、09-15、10-05、ce76e78、13-06f、14-03、15-02、17-07）都在 90% 以內；其他音軌列不比原稿長；(pause) 數量不變。
- 讀音：「二三歩」改「二、三歩」避免 TTS 唸成二十三步；其餘讀音政策不變。
- 這 20 列列在 `EP1_補充改動清單_codex_ja.csv`（也附加到 `EP1_改動清單.csv` 末尾）。

## Codex 定稿審查（德文，2026-12-26）

- 送審範圍：德文字幕 sub_de 與國際版德文音軌 track_de 所有改過的列（含 27 格補稿），共 83 項。
- Codex 回報 19 條：WRONG 8、LOSS 7、UNNATURAL 4。採用 18 條，實際改 19 列：sub_de 8 列、track_de 11 列。
- 沒採用 1 條：12-11d#2 字幕「übers Powerwalking hinaus」被說不道地。「Powerwalking」在本集字幕和音軌各用了 3 次（11-03、12-11d、12-24），是刻意統一的術語，單改一處反而不一致，保留。
- 一條照上下文調整：ce76e78 音軌，Codex 說漏了「發現了一件事」，但上一格 12-18d 音軌已經說了「entdeckte … etwas」，所以只補「跑多快」這層（fürs Tempo gilt dieselbe Regel）。
- 改完重跑：去 AI 腔檢查 sub_de、track_de 都 PASS；27 格預算（09-02d、ce76e78、13-06f、09-15、12-16、14-16、17-07）都在 90% 以內（14-16 剛好貼著上限）；其他音軌列不比原稿長；(pause) 數量不變。
- 這 19 列列在 `EP1_補充改動清單_codex_de.csv`（也附加到 `EP1_改動清單.csv` 末尾）。

## Codex 定稿審查（西文字幕，2026-12-26）

- 送審範圍：西文字幕 sub_es 所有改過的列，共 84 項。
- Codex 回報 14 條：WRONG 4、LOSS 7、UNNATURAL 3，全部採用，實際改 14 列。
- 主要是去 AI 腔那一輪為了避免重複，把「guía de supervivencia」改成「guía del Doc」、「pistola eléctrica」改成「pistola」，Codex 認為漏了資訊。中文本身就重複「生存指南」「電擊槍」，所以改回去（06-10、09-13d、15-02、04-N15、14-06）。
- 一處沒照 Codex 字句：16-04#2 用「a tus espaldas」而不是「detrás de ti」（本集已重複 3 次）。
- 改完重跑：去 AI 腔檢查 PASS。
- 這 14 列列在 `EP1_補充改動清單_codex_es.csv`（也附加到 `EP1_改動清單.csv` 末尾）。
