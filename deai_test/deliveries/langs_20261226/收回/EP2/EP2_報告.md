# EP2 外語稿報告（2026-12-26）

- 句數 207，中文照送出檔一字不差。
- 中文有改的格 11 格：track_en／track_ja／track_de 已於 2026-12-26 照新預算補上（見下方「補 27 格音軌」）。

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

## 補 27 格音軌（2026-12-26，本集 11 格）

- 預算：`27格_新預算.csv`，每格合計壓在上限的 90% 以內（英文算字數、日文德文算字元，含標點，不含 (pause)）。
- track_en 來源：直接用 en 一字不差 8 列（可共用配音）；沿用舊音軌稿（中文意思沒變、放得進）3 列；新寫或改寫 9 列。
- track_ja／track_de：舊音軌稿放得進且中文意思沒變的照舊，其餘照字幕濃縮或新寫；多列的格照中文句子拆列。
- 檢查：格數、(pause) 數量、≤90% 預算全過；三欄各自重跑去 AI 腔檢查（超額度 0、集內重複 0、跨集 0、句首連接詞 ≤10%）全 PASS；英、日、德母語審稿各一輪，意見已套用（英 4、日 4、德 7 條）。
- 日文讀音：「一匹」「一本」「博士（EP1）」照既定政策保留寫法（いっぴき／いっぽん／はかせ 為一般讀法，EP1 博士 Whisper 實測通過）；EP2 用「はかせ」。
- 改動清單：這 27 格的音軌列在 `EP2_改動清單.csv` 末尾，理由開頭「中文有改、整格重配」；舊稿欄放整格舊音軌（第 #1 列）。

| 格 | track_en 字數/上限 | track_ja 字元/上限 | track_de 字元/上限 |
|---|---|---|---|
| S00-4 | 14/17 | 27/28 | 59/72 |
| S02-6 | 15/23 | 33/39 | 86/98 |
| S04-3 | 25/25 | 41/41 | 100/106 |
| S07-9 | 38/39 | 63/66 | 158/169 |
| S08-1 | 25/25 | 37/38 | 89/97 |
| S11-1 | 11/12 | 24/25 | 61/66 |
| c112af3 | 20/21 | 37/40 | 95/103 |
| S12-1 | 10/11 | 13/14 | 35/37 |
| S12-2 | 44/44 | 82/85 | 208/216 |
| S13-16 | 25/27 | 45/46 | 115/118 |
| S15-1 | 13/14 | 22/23 | 59/61 |

- Codex 審查：英、日、德、西四種語言都已審，見下面各段。

## Codex 定稿審查（2026-12-26，四種語言）

送審範圍：每種語言所有改過的列（含 27 格補稿）。WRONG／LOSS 照規則一律改；UNNATURAL／TTS 逐條判斷。改完每欄都重跑去 AI 腔檢查（全 PASS）、27 格預算（≤90%）、音軌不比原稿長、(pause) 數不變。各語言清單：`EP2_補充改動清單_codex_<語言>.csv`，也附加在 `EP2_改動清單.csv` 末尾（理由開頭「Codex 定稿審查 2026-12-26」）。

### 英文（en＋track_en）
- Codex 回報 24 條（WRONG 5、LOSS 13、UNNATURAL 5、TTS 1），全部採用，實際改 27 列：en 14、track_en 13。
- 幾處沒照建議字句：S13-11「地球上」用 on the planet（life on Earth 本集已重複 3 次）；S12-2 音軌第一句改成「Barely there, and a huge boom…」壓進 27 格預算；S07-11 音軌改成跟 en 一樣的過去式。
- 改後 track_en 有 6 列變成跟 en 一字不差（S02-6、S13-11、S13-12、S13-13、S15-2 等），可共用配音。

### 日文（sub_ja＋track_ja）
- Codex 回報 18 條（WRONG 2、LOSS 11、UNNATURAL 5），採用 17 條，實際改 18 列：sub_ja 2、track_ja 16。
- 沒採用 1 條：S00-4#1「疑問はひとつ」漏「大概」。這格預算只有 27.9 字，三列已用 27 字，放不下「多分」；改用「一つ」省一字，讓 #2 補回「戻った」（回來）。
- 預算內調整：S08-1#2「翻背包」用「リュックを漁る」；S13-16#2 寫成「一匹でも間違えたら君は消えるかも」避免像數錯一隻。
- 讀音政策不變（みっか、はかせ 等）。

### 德文（sub_de＋track_de）
- Codex 回報 18 條（WRONG 5、LOSS 12、UNNATURAL 1... 含音軌／字幕各一），採用 17 條，實際改 17 列：sub_de 8、track_de 9。
- 沒採用 1 條：S04-3 音軌「Eine Herde Alamosaurus」被說口語不順，建議「Alamosaurus-Herde」。德文音軌規則不用連字號複合詞（TTS），恐龍名維持原樣，保留。
- 幾處沒照建議字句：S04-8、S05-10 字幕用「am Himmel」（Stern da oben 本集已重複 3 次）；S12-2 音軌第一句用「kracht's von Süden」、第二句去掉 Erst，壓進 27 格預算；S10-4、c8c24dd 音軌縮短，不比原稿長。

### 西文字幕（sub_es）
- Codex 回報 16 條（WRONG 4、LOSS 9、UNNATURAL 3），全部採用，實際改 16 列。
- 多半是去 AI 腔那輪為了避免重複或縮短而漏掉的詞（時光機、玻璃珠、回家、大浪），照中文補回。
