# Episode01 style sheet（整集統一用語）

所有翻譯者和審查者都必須遵守。內容依據系列規則、使用者決定（D1–D5）和已定稿的試譯（001–015）。

## 1. 全集通則

- **時態**：旁白一律用**現在式**（"You're running", "The Doc pulls the lever"）。原文是事後說明或回顧時（例如「上次」「今天早上」），照語意改用過去式。
- **人稱**：第二人稱 "you"。主角和博士都不開口說話；原文引述博士說的話（「博士說：……」），可以用間接引語，也可以加引號，但同一段要統一。
- **長度**：英文不用對齊中文秒數（畫面會配合聲音），但句子要精簡、好念。
- **標點**：不用破折號（—）。`（停）` 一律寫成 `(pause)`，位置和數量都要相同。英文引號用直引號 `"`。
- **畫面和旁白不一致時，以旁白為準。**
- **避免 AI 腔**（TRANSLATION_RULES.md 5.7）：除非原文本來就有對應的語氣，否則不要用 crucial、delve、pivotal、Here's the thing、Truth is 這類說法；也不要每句都加刻意的開場詞。
- **說書口吻的開場詞要變化**：「其實啊」「話說」「所以啊」在全片很常出現，英文輪流用 Actually / So / See / Now / Turns out 等，不要連續重複同一個。011 已經用過 "Trouble is"。

## 2. 固定用語

| 中文 | 英文 | 備註 |
|---|---|---|
| 博士 | the Doc | 一律用這個稱呼 |
| 回家按鈕／那顆按鈕 | the home button（第一次出現時可以說 "a button wrapped in a mess of duct tape"） | 全片同一個物件 |
| 生存指南 | the survival guide | |
| 電擊槍 | the stun gun | |
| 充電線 | the charging cable | 011 已定稿 |
| 樣本袋 | a sample bag | |
| 洋芋片 | a bag of chips／the chips | 美國人說 chips |
| 帽子 | your hat | 主角戴的探險帽，129 被叼走 |
| 拍一下（博士修機器的招式） | give it a smack／smack | 038 和 168–169 必須用同一個動詞 smack |
| 隧道 | the tunnel | 時光隧道 |
| 實驗室 | the lab | |
| 系辦的助理 | your department's admin assistant | 009-02 已定稿 |
| 延畢兩年 | year six of a four-year degree | 009-01 已定稿；110 回收這個說法時要簡短 |
| 學分 | credits；體育學分 → PE credits | 156 |
| 學生證 | student ID | |
| 履歷 | résumé（TTS 稿寫成 resume） | |
| 基地台 | cell tower | |
| 雞排（111） | a piece of fried chicken | D5 在地化；在 change_reason 記錄 |
| 恐龍名 | 照 glossary.csv：T. rex、teenage T. rex、Ankylosaurus、Edmontosaurus（旁白說「鴨嘴龍」→ duck-billed dinosaurs／Edmontosaurus 二擇一並統一）、raptor、Pachycephalosaurus、Struthiomimus、Triceratops、Stegosaurus | |
| 人名 | Hirt（德國科學家）、Alexander（英國動物學家）、Wilson | |
| 地名 | Hell Creek、Montana、the Rockies | |

## 3. 單位換算（D2：英制為主）

| 原文 | 旁白寫法 |
|---|---|
| 時速二十四公里（一般人） | about 15 miles an hour |
| 時速四十四公里（奧運選手） | about 27 miles an hour |
| 九十公斤 | about 200 pounds |
| 兩千七百公斤（025、099） | about 6,000 pounds（關鍵數據，第一次出現時加上 "around 2,700 kilograms"） |
| 八公噸（067） | about nine tons |
| 時速十九公里（089，暴龍最快速度） | about 12 miles an hour（關鍵數據，並列 "or 19 kilometers an hour"） |
| 時速二十四到三十二公里（118） | about 15 to 20 miles an hour |
| 九百公斤（133） | about 2,000 pounds |
| 時速五十三公里（133、153） | about 33 miles an hour |
| 時速三十幾公里（106） | over 20 miles an hour |
| 年均溫十一、二度（057） | around 52 to 54 degrees Fahrenheit |
| 五十五度（視野重疊角度） | 55 degrees（角度，不換算） |
| 六千六百萬年 | 66 million（2026-12-18 起中文已全部統一為六千六百萬；v2 以前有 66.5 million） |
| 兩億、一億四千五百萬 | 200 million、145 million |

數字在 TTS 稿裡可以用阿拉伯數字（ElevenLabs 會正確念出），年代寫成 1902、2017、the 1970s。

## 4. 跨段落伏筆（一定要對上）

| 先出現 | 回收 | 要求 |
|---|---|---|
| 001–005 冷開場 | 145–149 重播 | 145、146、147、148 **逐字沿用** 001、002、003、004。149 第一句沿用 005 的 "Oh, and it's gaining on you."，第二句要呼應 006 的 "end up here" |
| 001-01 "You're running, and the ground under your feet is nothing but mud. And the trees on either side are three stories tall." | 145-01 | 逐字相同 |
| 002-01 "And you've never run this fast in your life." | 146-01 | 逐字相同 |
| 003-01 "But the thing behind you is even faster." | 147-01 | 逐字相同 |
| 004-01 "Its mouth alone is bigger than your whole body." | 148-01 | 逐字相同 |
| 006-01 "...how on earth did I end up here?..." | 149-01 第二句 | 用 "end up here" |
| 009-01 延畢 "year six of a four-year degree" | 110-01 | 簡短回收 |
| 011-01 只有一條充電線、給了手機 | 120–121（電擊槍沒電、手機 100%）、182（手機充飽） | 用 charging cable／charged 等詞，讓觀眾聽得出關聯 |
| 013-01 "And last time, he said he'd pay, too." | 180-01 | 用 "That's what he said last time, too." |
| 008 帳單 | 181 又多一張帳單 | 用 bill |
| 036 選洋芋片不選指南 | 165–166 把洋芋片給甲龍 | chips |
| 035／050／075／136 生存指南留在實驗室 | 全片 | survival guide、the lab |
| 038 博士拍機器 | 168–169 主角拍按鈕；「博士做的東西都要拍一下才會動」 | smack |
| 047 「那顆石頭，眨了一下眼睛」 | 160 「那顆石頭，眨了一下眼睛——甲龍被吵醒了」、162 「石頭還記得你」 | 047 定為 "Then the rock blinks."；160 開頭沿用 "the rock blinks" |
| 023／025／029 博士的三課（Lesson one／two／three） | 099、115、151 | 「不大不小、剛剛好的」一律用 **"just the right size"**（025、099、115）；「跑得越快，就越難轉彎」一律用 **"The faster you run, the harder it is to turn."**（029、151） |
| 068 文章〈遇到暴龍的三個求生秘訣〉→ "Three Tips for Surviving a T. rex" | 069／071／073 → **"Tip one:" "Tip two:" "Tip three:"**；079–086 解釋時沿用 | |
| 027／028 主角滑手機 | 全片 | scrolling on your phone |

## 5. 已定稿的試譯（001–015，口吻參考）

見 `trial/narration_en.csv`。翻譯其他段落時，語氣和節奏要和這些句子一致。
