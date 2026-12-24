# Netflix 專業影視翻譯指南：整合至既有 Manga Localization 流程
## Codex 執行補充規格｜美式英文旁白、配音與多語言字幕

版本：1.0（2026-12-06）  
主規格：`manga_localization_codex.md`  
用途：補強已完成漫畫式動畫的在地化翻譯與品質審查；不是重新編劇，也不是 Netflix 正式交付認證。

---

## 0. 給 Codex 的指令

同時閱讀本文件及主規格 `manga_localization_codex.md`。將以下 Netflix 官方公開指南的適用原則融入既有流程，優先沿用既有檔案、程式、資料格式及翻譯規則，不新建另一套相互競爭的流程，不要求使用者另外準備新的漫畫圖片。

**本文件是補強主規格，不取代主規格。** 當 Netflix 影視製作的特定規則與本專案固定漫畫結構的要求不一致時，以使用者已確定的漫畫／動畫限制為最高優先：

- 不改變原始劇情、畫面、分鏡數量及順序。
- 不新增、刪除、合併、拆分、移動原始旁白／台詞單位。
- 原意、科學資訊、敘事人稱、笑點及笑點揭曉的位置必須保留。
- 可以改變同一格內的英文措辭，使其自然、口語化。
- 字幕與配音稿是不同成果；字幕可以為閱讀而重新分段或適度精簡，但不得修改原始旁白、改動影片或讓資訊提前揭露。

先檢查當前專案，將下列規則真正加入翻譯、審校及驗證階段。若現有工作流程尚未實作，依主規格實作；若已有流程，僅修改必要部分。

## 1. 官方參考資料

下列皆為 Netflix Partner Help Center 公開文件。Codex 首次配置流程時應閱讀適用章節，將有用的原則整理成自己的專案規則，不需要下載 Netflix 影片、字幕庫、劇本或模型，也不需要 Netflix 帳號或 API。

| 代號 | 官方文件與網址 | 如何使用 |
|---|---|---|
| N1 | [Dubbing Creative Guidelines – Films & Series (English)](https://partnerhelp.netflixstudios.com/hc/en-us/articles/11220839130771-Dubbing-Creative-Guidelines-Films-Series-English) | 英文旁白／配音翻譯；Translation/Adaptation、Voice Casting & Performance |
| N2 | [Dubbing Guiding Principles (English)](https://partnerhelp.netflixstudios.com/hc/en-us/articles/10374313428243-Guiding-Principles-English) | 原作者意圖、在地觀眾接受度及配音演繹 |
| N3 | [English (USA) Timed Text Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide) | 美式英文字幕、拼字、標點、稱謂及語言規則；分清 SDH 與跨語言字幕 |
| N4 | [Timed Text Style Guide: General Requirements](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) | 字幕長度、換行與術語一致性 |
| N5 | [Timed Text Style Guide: Subtitle Timing Guidelines](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines) | 字幕時間、音畫同步及避免提早透露笑點 |
| N6 | [Timed Text Style Guides – 各語言指南索引](https://partnerhelp.netflixstudios.com/hc/en-us/sections/22463232153235-Timed-Text-Style-Guides) | 德文、日文、法文、西文等目標語言字幕規則 |
| N7 | [Timed Text Style Guide: Subtitle Templates](https://partnerhelp.netflixstudios.com/hc/en-us/articles/219375728-Timed-Text-Style-Guide-Subtitle-Templates) | 多語言翻譯的上下文註釋、術語及翻譯模板 |

注意：這些是 Netflix 對其內容所使用的製作指引。本專案借鑑其專業原則，不宣稱得到 Netflix 官方認證，也不需要照搬其交付格式、演員選角、錄音室、商標、音軌分類等專屬要求。字幕數字限制以實際查閱到的最新目標語言版本為準。

若 Codex 無法連線上述網址，仍可使用下文已整理的原則，並在報告記錄哪些來源未能直接重新確認。不要因此阻止翻譯；不要把未查閱的文件宣稱為已查閱。

## 2. 整合方式總覽

```text
既有中文漫畫旁白／台詞、ID、原始漫畫圖片（如有）
                    ↓
主規格 Step 1–2：閱讀完整故事、對應分鏡與上下文
                    ↓
主規格 Step 3：忠實英文初譯
                    ↓
主規格 Step 4：美式口語在地化
             ＋ Netflix N1、N2 配音創作原則
                    ↓
主規格 Step 5：忠實度、語言、笑點與配音品質審校
             ＋ Netflix N1、N2 審查清單
                    ↓
主規格 Step 6–7：驗證 ID、數量、順序 → 英文旁白
                    ↓
ElevenLabs 等配音工具（本文件不要求新增配音工具）
                    ↓
取得最終旁白音訊及實際影片時間軸
                    ↓
可選：主規格 Step 9 → 多語言字幕
             ＋ Netflix N3–N7 字幕語言與時間規則
```

**核心差異**：Multimodal Manga Translation 處理如何理解漫畫及固定文字對應；Netflix 指南補強如何讓英文台詞自然、忠實、可演繹，以及如何將字幕做得順眼、清楚且不劇透。

圖片只利用原本就有的漫畫圖片作為上下文；如果全文足以確定語意，可先完成文字翻譯，對反諷、歧義、視覺笑點與劇情關鍵句優先回看原格。沒有圖片時不得聲稱完成視覺檢查，也不要求為翻譯另畫圖片。

## 3. 將 Netflix 配音指南加入 Step 3–4

### 3.1 建立可重複使用的翻譯規則

依 N1 的翻譯與改編、N2 的配音創作原則，加入以下專案檢查項目。這是適配本漫畫專案的規則，不是 Netflix 文件的逐字轉載。

| 原則 | Codex 必須如何執行 |
|---|---|
| 原始意圖 | 首先保留每句話的功能：解釋、警告、反諷、鋪陳、揭曉、驚訝等。 |
| 口語自然 | 使用當代自然美式英文，依語境採用口頭慣用語；不要每句都強加俚語。 |
| 情緒對等 | 不任意加強或弱化原來的幽默、恐懼、認真或諷刺，也不自行加入粗話。 |
| 語言風格對等 | 若角色或敘事刻意正式、古老、天真或技術性高，不一律改成流行口語。 |
| 原意優先於同步 | 在指定配音長度內適度調整同一格措辭，但不能以配音時間為由刪掉必要事實。 |
| 術語調查 | 不確定恐龍名稱、科學術語、歷史人名或事實指涉時，查可靠來源並使用確認的術語；不能自行修改原故事事實。 |
| 既定名詞 | 延續既有集數的角色、道具、專有名稱及譯法。 |
| 文化語氣 | 尋找在美國語境有相近作用的表達，不任意將原地點、文化身分、商品或具體事物換成另一國版本。 |

若原作有既定的第二人稱旁白（例如恐龍生存系列的 “you”）或無聲 HERO 角色，保持原樣。不要誤改為人物對話、多人配音或第三人稱解說。

### 3.2 翻譯例子（自製示例）

| 中文原句 | 不自然／錯誤 | 合適的在地化 |
|---|---|---|
| 你想太多了。 | You are thinking too much. | Think again.（語境為否定對方推論） |
| 這下好了。 | That's good now. | Well, that's just great.（確定為反諷才採用） |
| 現在你最好趕快跑。 | At present, you had better run quickly. | Now you'd better run. |

相同中文句子在不同情境可能需要不同英譯。若惡劣情境下的「這下好了」是反諷，不能翻成真心稱讚；反過來也不應無理由製造反諷。圖片／前後文是判斷語境的證據。

### 3.3 將補充規則寫進翻譯提示詞

在主規格原有英文 prompt 後加入：

```text
Apply the project-adapted principles from Netflix's English dubbing
guidelines: preserve the original creative intent and emotional
register; use idiomatic spoken American English where the source
and context call for it; do not make the language coarser or milder
than intended. Use established terminology and investigate ambiguous
specialist vocabulary when necessary.

Prioritize the original meaning and intended effect over arbitrary
length or sync constraints. Fit the existing shot without changing
the plot, line IDs, visual content, narrative perspective, or timing
of reveals. Dialogue naturalness is not permission to invent jokes,
actions, facts, cultural substitutions, or extra information.

The deliverable is a spoken narration script, not a subtitle file.
Do not apply subtitle character-per-line limits to the narration.
```

### 3.4 配音時的額外處理（可選）

如果使用者提供最終配音長度或希望控制語氣，可額外提供 `delivery_notes` 欄位，例如「乾式幽默」「真心驚訝」「略停頓，保留下一格笑點」。

這些是給配音製作參考的備註，**不是英文旁白正文**。只有當配音系統確實支援相關標記時，才可在另存的配音專用檔案中加入格式。不要讓 TTS 讀出原本不該出現的註釋。

沒有實際錄音或音訊時，配音時間僅能估算；有錄音後再測量、檢查是否超過時間。若台詞太長，先在同一格內尋找更簡潔的忠實表達；仍無法兼顧則標記 `DURATION_REVIEW_REQUIRED`，不得擅自改影片、切掉必要資訊或將笑點移至其他格。

## 4. 將 Netflix 原則加入 Step 5–7 的品質審查

沿用主規格的品質審查及程式驗證，不另做一套重複評分。補充以下 reviewer 清單：

| 檢查 | 判定問題 |
|---|---|
| 意圖／情緒 | 譯文是否改變原句的功能、語氣強度、情緒或人物聲音？ |
| 美式口語 | 念出來有沒有翻譯腔、不自然的長句或不合適的俗語？ |
| 笑點 | 是否保留同一笑點與揭曉位置，而未新增笑話？ |
| 專有名詞及事實 | 有無不一致、遺失、擅改數值或錯誤的專業用語？ |
| 配音節奏 | 同一格能否自然說完？若已提供實際時長，是否符合？ |
| 語境 | 是否出現與可見漫畫畫面矛盾的內容？缺圖或未查驗時是否有標示？ |
| 分鏡 | 所有原始 ID、行數、前後順序、空白格是否保持不變？ |

使用現有 `localization_review.csv`，需要時增加：

- `intent_pass`：原意及話語功能保留（PASS / FAIL / REVIEW_REQUIRED）
- `register_pass`：語氣強度及風格（同上）
- `terminology_status`：術語符合既有譯名／仍待確認
- `delivery_notes`：可選的情緒與節奏指引
- `duration_seconds_actual`：只有實際取得音訊時填寫
- `duration_status`：PASS / DURATION_REVIEW_REQUIRED / NOT_MEASURED

有語意、分鏡或笑點位置錯誤時，必須定向修正再驗證。AI 的自我評分不是 Netflix 認證或美國母語者實測結果。

最終英文旁白仍交付至主規格規定的 `narration_en.csv` 及 `narration_en.txt`，不改變原始資料結構，也不把字幕規則誤作旁白翻譯限制。

---

## 5. 多語言字幕：Netflix N3–N7 的整合（使用者需要時才啟用）

### 5.1 字幕與旁白應分兩種工作模式

| 模式 | 文字基準 | 目的 |
|---|---|---|
| 英文配音稿 | 原始中文、固定漫畫語境 | 可自然說出口，忠實傳達原意 |
| 英文字幕／CC（英文配音影片） | 最終英文實際配音 | 盡量與所聽內容一致；僅因閱讀及同步需要精簡 |
| 其他語言字幕（英文配音影片） | 原始中文的原意＋英文最終配音及畫面 | 自然目標語言、語意等效、與實際影音一致 |

例如，德文與日文字幕不必模仿美式英文的語序，但應該讓觀眾在同一時間理解原故事的相同意思。若英文配音與中文原稿出現實質衝突，先標記並查明原因；必要時修正英文配音稿，而不是讓德文字幕自行講述另一個故事。

### 5.2 建立共用翻譯／字幕模板

借鑑 Netflix N7 的註釋思想，以現有 manifest 和配音稿為基礎保留：

| 欄位 | 用途 |
|---|---|
| `shot_id` / `line_id` | 原始漫畫分鏡與台詞的追溯關係 |
| `source_zh` | 中文原始意思 |
| `target_en_us` | 最終英文配音文字 |
| `start_time` / `end_time` | 實際影音時間；若尚無音訊則不假設為最終時間 |
| `context_notes` | 專有名詞、文化含義、反諷、雙關語、笑點解說 |
| `reveal_boundary` | 不得提早顯示的揭曉點；如適用 |
| `glossary` | 各語言採用的固定人名、恐龍名、道具與術語 |

不要使用英文字幕作為其他字幕的唯一翻譯來源。中文原始意思保留在模板中，英文實際配音主要用於確認外語觀眾聽到的資訊及字幕時序。

### 5.3 每種字幕語言使用對應規則

首次新增語言時，從 N6 的官方索引選取正確版本，例如 German、Japanese、French (France)、Spanish (Latin America)；指定實際目標市場，避免混用地域版本。並建立可讀取的字幕設定檔，以該語言當時的正式指南為準。

下表僅列可直接參考的通用／美式英文數值，不得套用至所有語言，也不得套用至口說旁白：

| 字幕參數 | Netflix 參考值 |
|---|---|
| 每個字幕事件行數上限 | 2 行（N4） |
| 字幕事件時間 | 通常 5/6 秒至 7 秒（N4） |
| 美式英文每行字元上限 | 42（N3） |
| 美式英文讀速上限 | 成人 20 字元／秒；兒童 17 字元／秒（N3） |
| 德文、日文等字元及讀速限制 | 依各自語言指南確認，不使用英文預設代替 |
| 影片幀率 | 使用實際 fps；時碼及幀間隔檢查依 N5 轉換 |

配音稿不受每行 42 字元、兩行、20 CPS 的限制。這些只屬於字幕。

Netflix 規格通常要求依特定交付格式製作字幕；本專案是 YouTube 使用，優先產出適合既有流程的 UTF-8 SRT／VTT，不需仿造 Netflix 的 TTML 交付格式。

### 5.4 字幕時間軸與笑點

根據實際配音音訊及影片時間：

- 讓字幕在對應語音開始附近出現，閱讀時間應足夠；依實際畫面切換及其他字幕安排結束時間。
- 避免不必要地讓字幕跨過漫畫畫面切換，尤其是在前後句獨立時。
- 不能在配音或畫面揭曉前顯示笑點、答案、突發事故、角色身份等重要資訊。
- 在自然的語法位置換行，避免將固定詞組及緊密句法結構割裂。
- 若每個事件超長，可在同一旁白／分鏡的內容範圍內拆成多個字幕事件，並保留對應的 `line_id`。這只改字幕顯示，不改旁白或分鏡結構。
- 依實際影片 fps 換算字幕間隔，必要時按 N5 調整；不得假設影片都是 24fps。
- 若因時間不足無法完全符合讀速與語意雙重要求，先嘗試語意等效的精簡及合法的時間調整，仍無法達成就標記供審查。不可刪除核心資訊。
- 實際播放一遍以確認語音、字幕及畫面一致；若沒有成品或無法播放，標記為未完成最終播放驗證。

### 5.5 字幕驗證與交付

每種語言獨立產生字幕檔，例如：

```text
localization_output/
  narration_en.csv
  narration_en.txt
  localization_review.csv
  validation_report.md
  subtitles/
    en-US.srt
    de-DE.srt
    ja-JP.srt
    subtitle_manifest.json
    subtitle_validation_report.md
```

語言只限於使用者實際要求的項目。未收到語言清單、配音音訊或最終時間軸時，可以準備字幕文字／模板，但不得宣稱最終 SRT 已經與實際影片同步。

字幕驗證至少包含事件時間順序、重疊、時長、每行字元數、行數、讀速、語意完整性、術語、笑點揭曉位置及原始旁白的可追溯關係。若使用者採用簡單的 YouTube 字幕規格，將 Netflix 參考規則作為參照，而非硬性假裝完整達標。

---

## 6. 實作及測試要求

1. 若現有流程以 Codex／GPT 本身完成翻譯，繼續使用，不額外引入模型、API 或訓練資料。
2. 將上述指南整理加入既有 prompt、style guide、review checklist 或驗證功能；維持既有檔案格式。
3. 選取實際有代表性的段落，至少包含一般敘述、反諷或笑點、專業術語；若已翻譯，僅針對這些行重新審校與必要修改。
4. 驗證原始中文與分鏡 ID 未改變，對照改進前後英文，明確列出改寫原因。
5. 有配音音軌及時間軸時再測試字幕；沒有就不要製造假的同步成果。
6. 在 `validation_report.md` 追加：參考文件與章節、已整合的規則、測試結果、尚待確認事項。
7. 不要求使用者先提供更多無關資料或自行訓練模型；真正缺少中文原稿、圖片對應或最終音訊時，僅回報具體缺漏及可完成的部分。

## 7. 可以直接交給 Codex 的啟動指令

> 請閱讀 manga_localization_codex.md 及 netflix_guidelines_integration.md。將後者的 Netflix 官方英文配音、字幕在地化及品質審查原則補入既有的漫畫翻譯流程，保留原本的固定分鏡、台詞 ID、中文原意、敘事人稱和笑點位置。用 Codex 本身進行自然美式英文翻譯及審校，不要另行訓練模型或重新編劇。Netflix 字幕指南只能用於字幕，不要套用到旁白稿；多語言字幕在使用者要求時才執行，並以原始中文、最終英文配音及實際影片時間軸為依據。請修改現有流程所需部分、執行可用素材的測試、驗證並交付，而不是只提出計畫。若網路或素材不可用，清楚說明限制，完成其他可執行的部分。
