# EP2 中文長度英文配音稿（1.25 倍）

用途：中文版 YouTube 影片附的英文音軌。英文整篇加速約 1.25 倍，每格要在那格畫面結束前講完。
這份稿只給這條音軌用，和正式英文版（`../narration_en.csv`）可以不同；事實、數字、笑點、前後呼應、格的順序都和正式版一樣。

## 檔案

- `EP2_fit125.csv`：每格一列。欄位 cid、en（這條音軌用的英文）、changed（和正式版是否不同）、words、budget_words、note。
- 151 格，changed=yes 的 73 格。

## 怎麼來的

1. 預算表 `EP2_budget.csv`（stickman 2026-12-21 給）：budget_sec =（中文格長 − 0.3）× 1.25。
2. 底稿：stickman 那邊 12-21 寫、審過、回譯檢查過、而且實際配音量過長度（151 格全部在上限內）的 `EP2_fit125.csv`。
   回譯檢查抓到的三處（S10-5 漏「博士上課說過」、S07-11 算過→think、S16-1 大陸變成冰）在底稿裡已修正。
3. 本次對照 EP2 用語表（`../episode_style_sheet.md`）再改 4 格，其餘逐字沿用底稿：
   - S10-5：回收 EP1 Lesson one 的原句 "The bigger the animal, the slower it runs."
   - S13-2：Gulf Coast → the Gulf of Mexico coast（固定用語）
   - S13-7："averaging 50 degrees Fahrenheit colder" → "and about 50 degrees Fahrenheit colder"
   - S15-3：rent → the price of borrowing the time machine（rent 暗示付錢，和「沒有錢」的笑點衝突）
   這 4 格要重新配音量長度；估算都在上限內（note 欄有估值）。
4. 動畫同步的三格 S07-4、S07-5、S07-11 文字與 12-21 量過、調過停頓的版本逐字相同，沒有動。

## 檢查過的

- 每格 (pause) 數量與位置 = 中文（停）。
- changed=no 的格與正式版逐字相同。
- 沒有破折號；固定用語（Rocky、the Doc、tiny glass beads、oven cranked all the way up ×2 逐字相同、ring of mountains、a little peak in the middle、home button、smack、survival guide、student ID、shooting star、the center of the Earth）都在。
- 字數超過 budget_words 的格，note 欄寫了 12-21 實測音檔長度仍在上限內。
