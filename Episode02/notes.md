# Episode02 補充說明

## 這是什麼

YouTube 科普動畫第 2 集，改編自 Cody Cassidy《How to Survive History》第 2 章（Chicxulub 小行星）。系列設定、語氣、單位、稱呼全部沿用 Episode01（見 `../Episode01/notes.md`、`../Episode01/localization_output/episode_style_sheet.md`）。

- `images/` 一張圖＝一格，照播放順序編號，共 151 張（製作端 S00-5 格是無旁白的格，沒有選用圖，不列）。
- `dialogue_zh.csv` 每列＝製作端該格 narration 陣列的一句；同一格可以有好幾列。
- `image_map.csv` 把圖號對回製作端的格子代號（cid），翻譯不用管，但要保留。
- 正本：`stickman_pipeline/studio/data/how_to_survive_history/EP2/storyboard.json`（2026-12-21 讀取，status=active 的格）。

## 對白

- 全部是旁白，第二人稱「你」。主角、博士沒有台詞。
- `（停）` 是停頓記號，英文寫成 `(pause)`，位置數量相同。
- 開頭冷開場（001–004：甲龍帶著背包跑、天上掉小玻璃珠）是後段 S10、S11 發生的事；用語要接得上。

## 角色與固定梗（沿用 EP1）

- 甲龍「石頭」：EP1 主角以為牠是一顆石頭，結果牠眨眼；EP1 主角把洋芋片給牠（「六千六百萬年來地球上的第一包洋芋片」）。EP2「這是牠這輩子吃到的第二包洋芋片」回收這個梗。
- 主角的背包（裝學生證、回家按鈕）在 EP1 結束時留在白堊紀。
- 博士賴帳、回家按鈕要拍一下（smack）、生存指南（這一集主角總算帶了，塞在背包裡）。
- 「（見上集）」是旁白的一部分（似鴕龍叼著的是 EP1 被叼走的帽子）。
- 片尾彩蛋（最後一格）製作端已有一版英文，可參考。

## 用途

ElevenLabs 配音（Zhao 聲音），畫面配合英文聲音長度（情況 A）。單位英制為主（D2）。
