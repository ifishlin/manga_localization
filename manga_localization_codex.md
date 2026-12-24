# 漫畫專業翻譯與美式英文在地化（Manga Localization）
## Codex 執行規格｜繁體中文旁白／台詞 → 美式英文口說稿

版本：1.0  
用途：已完成劇情、圖片及中文旁白的 2D 漫畫式動畫，例如穿越時空／恐龍生存系列。  
目標：以專業漫畫翻譯者的方式工作，讓英文版聽起來像美國人原本就會這樣說，而不是重新編寫故事。

---

## 0. 給 Codex 的任務說明

**閱讀本文件並直接執行。不要只回覆建議或流程說明。**

1. 先檢查當前專案的資料夾、中文旁白檔、分鏡圖片及現有的翻譯規則。
2. 參考第 2 節的研究與 GitHub 專案；優先理解其翻譯策略，而非照搬完整研究程式。
3. 建立可重複使用的翻譯工作流程、必要的資料對應及驗證工具，並對已提供的素材進行翻譯。
4. 優先使用 Codex 自身模型作為翻譯者和審校者，不預設需要安裝新模型、申請 API 金鑰、訓練模型或付費服務。
5. 不修改原始中文檔、圖片、分鏡結構或劇情。所有新成果另存於輸出目錄。
6. 若真的缺少原始中文、分鏡對應或無法讀取圖片，先完成可進行的工作，列出具體缺漏；不可推測對應、假裝看過圖片或把缺漏當成翻譯已完成。

**任務類型：忠實的在地化翻譯（translation + localization），不是自由改編（adaptation）或重新編劇。**

## 1. 不可違反的核心規則

把整部動畫想像成已出版的日文漫畫，例如一本漫畫要推出美國英文版。翻譯者可以改變措辭，但不能改變畫格或故事。

| 必須保留 | 允許調整 |
|---|---|
| 原始分鏡 ID、數量與順序 | 英文語序、句型、慣用語 |
| 每格旁白／對白所傳達的資訊 | 美式口說用詞、縮寫、自然停頓 |
| 動作、事件、角色、因果關係 | 為相同意圖選擇自然的英文表達 |
| 敘事人稱、角色性格、情緒強度 | 若原文為雙關語，可找同等作用且配合原畫面的英文表達 |
| 原有笑點、鋪陳、回收、揭曉的位置 | 在不損失語意及笑點下適度精簡 |
| 既定專有名詞、數字、科學資訊 | 英語受眾習慣的表達；單位轉換僅在允許時進行 |

禁止：

- 增加原文沒有的笑話、比喻、事件、事實、主觀評價或台詞，即使能讓旁白更好笑。
- 將後面一格的資訊提前揭露，或將上一格內容延遲到下一格。
- 合併、拆分、交換、刪除任何原有翻譯單位；同一格如有多句獨立台詞，須各自保留其行 ID 和順序。
- 為配合翻譯而修改畫面、分鏡數量、角色動作、道具或劇情。
- 過度使用美國俚語、網路迷因、髒話或刻意製造喜感，使旁白語氣比中文原稿更強烈。
- 以畫面中出現的資訊補寫原文未說出的旁白；圖片是理解工具，不是新增內容的許可。

## 2. 必須參考的公開研究及 GitHub 專案

### 2.1 主要研究：Multimodal Manga Translation

- GitHub：https://github.com/plippmann/multimodal-manga-translation
- 論文：https://aclanthology.org/2025.coling-main.232/
- 預印本：https://arxiv.org/abs/2411.02589
- 翻譯程式：https://github.com/plippmann/multimodal-manga-translation/blob/main/translation.py
- 研究流程：專案中的 `full_pipeline_evaluation.ipynb`、`translation.py`、`api_handler.py`

Lippmann 等人的 COLING 2025 研究比較多種漫畫翻譯流程，其中 PBP-VIS（按頁翻譯文字＋頁面圖片）與 PBP-VIS-NUM（文字編號＋對應的視覺資訊）在其漫畫翻譯實驗中表現最佳。這不是一個另外訓練的漫畫翻譯模型；原研究使用 GPT-4 Turbo 呼叫流程，主要價值在於如何提供文字、圖像、編號以及結構化翻譯結果。

**對本專案的適配方式：**

- 原研究的漫畫頁面 → 本專案的一組連續分鏡／同一場景。
- 原研究的對話框編號 → 已存在的分鏡 ID 與台詞行 ID。
- 原研究的對話框文字 → 已有的繁體中文旁白／台詞檔。
- 原研究的畫面 → 每格已完成的圖片。
- 保留原研究的上下文輔助與輸出對應思想，不需要其 OCR、文字框偵測、GPU 安裝、研究資料集下載或漫畫排版流程。
- 參考研究的程式設計：以編號傳入要翻譯的台詞，傳入對應圖片，輸出結構化資料，檢查輸出數量和 ID 是否完全一致，失敗時重試。
- 研究的結論是其資料與實驗上的結果，不能直接宣稱本系統一定優於任何其他模型，或已證實能做到美式喜劇的最佳翻譯。

### 2.2 輔助：美式在地化與口語

- Target Market Localizer：https://github.com/SavrinaYu/target-market-localizer
- CineFoundry 的 screenwriting skill：https://github.com/hojiahao/cinefoundry/blob/main/.agents/skills/screenwriting/SKILL.md
- Comic Translate：https://github.com/ogkalu2/comic-translate

可參考這些專案對自然口語、避免翻譯腔、情境理解、文化用語、術語一致性與稿件審查的規則；**只引入口語化及忠實翻譯相關原則**。不要引用其中改寫故事、增加 hook、改變劇情結構、要求每格固定特定字數等不符合本任務的規則。

如專案已安裝 `american-animation-localizer` Skill，優先讀取並整合其相關語言標準；若有與本文件第 1 節衝突的原則，以本文件的固定分鏡及忠實性約束為準。不需要修改既有 Skill 或複製完整外部專案。

## 3. 輸入資料與分鏡對應

沿用使用者現有檔案結構；以下僅為範例，不要求使用者重新整理所有資料。

```text
Episode01/
  images/
    001.png
    002.png
    003.png
  narration_zh.csv
  glossary.csv           # 可選：角色、專有名詞及對應譯法
  style_guide.md         # 可選：既定旁白風格
  localization_output/   # 新建；不可覆蓋原始素材
```

建議輸入使用 UTF-8 CSV 或 JSON。最少需要分鏡 ID 與中文文字，圖片檔名可從資料本身或已確認的 manifest 對應。

```csv
shot_id,line_id,image,source_zh
001,001-01,images/001.png,你以為躲在樹後面就安全了？
002,002-01,images/002.png,很遺憾，你想太多了。
003,003-01,images/003.png,暴龍的嗅覺可比你好上太多了。
004,004-01,images/004.png,現在，你最好趕快跑。
```

選用欄位：speaker、scene_id、duration_seconds、start_time、end_time、notes、context。保留所有原始欄位及 ID 字串（例如 001，不得數字化為 1）。若同一分鏡含數句，使用獨立 `line_id`。原本沒有旁白的空白行也應保留，翻譯欄位維持空白。

若原稿為 Markdown、文字檔、試算表或其他結構化格式，可先建立獨立的 `input_manifest.csv` 或 JSON，保存原始行號及檔案位置。不得以不可靠的檔名排序直接猜測配對。

## 4. 執行流程

### Step 1 — 讀取完整原文與檢查素材

- 確認每句中文文本與圖片的對應關係。
- 在開始翻譯前讀完整集中文旁白，理解故事進程、角色、敘事視角、笑點及伏筆。
- 維持一份簡潔的故事／人物／術語記錄（可選），只作為上下文，不新增至旁白。
- 標記圖片缺失、重複 ID、原稿缺漏或順序不明等問題。
- 已有譯名時沿用；沒有既定譯名則建立術語表，避免同一恐龍或道具名稱前後不一致。

### Step 2 — 建立有畫面輔助的翻譯批次

適配 PBP-VIS／PBP-VIS-NUM 的方法：

1. 按場景與敘事段落組成小批次；可從約 5–12 格起試，依場景長度、畫面大小和可讀性調整。
2. 將待譯批次的所有中文行、原始 ID 以及對應圖片提供給 Codex。若需要可製作帶 ID 的臨時接觸表（contact sheet），但必須保留原圖。
3. 提供鄰近前後文、全篇故事概要、已確認的術語及已確定譯文，並清楚標記「僅作為參考、不翻譯」的段落。
4. 每次只輸出當前待譯的 ID。不要讓看過未來劇情成為提前劇透的理由。
5. 如模型無法可靠看圖，標示該批次為 TEXT_ONLY_PENDING_VISUAL_REVIEW，不得聲稱是多模態翻譯。

### Step 3 — 第一輪：忠實語意翻譯

每個台詞行對應一個英文翻譯，先確保：

- 語意、動作、事實、因果、條件、人稱及情緒正確。
- 理解畫面幫助消除主詞、代詞、指涉、空間方向及語境的歧義。
- 保留角色設定；例如 HERO 是無聲行動角色，旁白以第二人稱 “you” 對觀眾敘事，不把旁白改成 HERO 直接開口對話。
- 確保科學描述、數值與專有名詞沒有被 AI 自行修改。
- 笑話的功能、鋪陳及笑點位置不遺失。

將此輪譯文保存為 `draft_en`，不得改動中文原稿。

### Step 4 — 第二輪：美式口語在地化

對每個英文初稿做語言審校，必要時在同一 ID 內重寫英文：

- 使用美國當代一般觀眾聽得自然的口語，不使用過於書面的翻譯句法。
- 適度使用 contractions，例如 “you're”, “don't”, “that's”，以及符合情境的短句。
- 優先尋找最貼切的美式慣用語，而非逐字對譯中文成語。
- 幽默強度應與原稿相當，保留反諷、冷幽默、驚訝與停頓，不自行新增 punchline。
- 可自然調整句中語序，但不將資訊移至另一分鏡。
- 不盲目縮短。先保留資訊與效果，再改善節奏。
- 配音時間若已提供，依實際語速檢查；估算字數或朗讀時間只能標為估算，不得宣稱已實際測量。
- 若是雙關語無法完美對應，提供忠實的首選翻譯並在審校記錄註明取捨；必要時另列替代譯法，不直接改造畫面或新增笑話。

優先讓美式英文聽起來像真人在講述原有的故事，而不是像在讀譯文。

### Step 5 — 第三輪：獨立品質審查

進行單獨的 reviewer pass，對比中文原文、對應畫面、英語初稿與最終稿，不只檢查英文文法。

| 評估項目 | 判斷標準 |
|---|---|
| 忠實度 | 是否完整保留意思、事實、因果、情緒、人稱 |
| 口語自然度 | 是否像自然美式英文旁白，而非翻譯腔 |
| 幽默保留 | 原稿的笑點、鋪陳、反諷有沒有保留，且未新增笑點 |
| 畫面配合 | 文字與原圖、角色動作、道具是否一致 |
| 分鏡約束 | 是否完全保持 ID、行數、順序、空白格 |
| 節奏與可說性 | 朗讀是否清楚順暢；有指定時長時是否可容納 |
| 一致性 | 名詞、語氣、人物稱呼與其他段落一致 |

每個可適用項目以 1–5 分記錄（5 為很好，1 為嚴重問題），並提供具體理由。若不是幽默句，可將 Humor 標記為 N/A。

接受條件：沒有新增、遺漏、移位或改變原意；語意、畫面和分鏡約束不得有重大問題。其餘低於 4 分的項目在可行時改進。AI 自評只是輔助，不能當成實際美國母語者驗證。

對有問題的行定向修改、再次審查，最多三輪重試。不得因改善某句而改動其他已合格的分鏡。仍無法解決者保留最佳忠實版本並明確標記 `REVIEW_REQUIRED`，說明原因和備選譯法。

### Step 6 — 用程式驗證輸出完整性

Codex 應建立或執行小型驗證工具（優先沿用既有語言與工具鏈），至少檢查：

- 輸入及輸出總行數相同。
- `shot_id`、`line_id` 一一對應，順序完全相同。
- 所有原始 ID 無遺失、無新增、無重複。
- 原始中文欄位完全一致。
- 原本無旁白的行不得新增英語；有旁白的行不得漏譯。
- 專有名詞的譯法符合已確認術語表。
- CSV 或 JSON 格式合法，保留 ID 的前導零，正確處理逗號、引號與換行。
- 若提供時長，輸出可能超時的行供檢查，不為通過字數檢查而犧牲語意。
- 禁止直接重寫原始輸入。輸出失敗時應修正對應或翻譯後再次驗證。

注意：程式只能可靠檢查資料結構等機械性條件；語意、文化及幽默品質仍需第 5 步的審校。

### Step 7 — 交付

至少輸出下列檔案至獨立目錄（可沿用專案既有命名規則）：

| 檔案 | 用途 |
|---|---|
| `narration_en.csv` | 原始欄位＋最終英語旁白 `target_en_us`；主交付檔 |
| `narration_en.txt` | 依原始順序排列的最終英文稿，供 TTS／ElevenLabs 使用；純文字不含審校備註 |
| `localization_review.csv` | ID、中文、初稿、最終稿、各項評分、修改理由、審校狀態、是否真的看過圖 |
| `glossary.csv` | 已確認的術語與保留規則（如有） |
| `validation_report.md` | 驗證結果、失敗／未確認項目、需要人工檢查的行、使用的模型方式 |
| `validate_localization.py` | 可重複執行的結構驗證程式（若專案無同等功能） |

可另外輸出每個分鏡的英文文字檔或 JSON 供現有配音流程使用，但不得改動已定義的行 ID 及順序。不要將額外的括號指令或聲音標籤寫進純英文稿；如果配音需要 delivery notes，另設欄位或另存檔案。

## 5. 翻譯指令模板（供 Codex 每次執行時使用）

```text
You are a professional manga and animation localization translator.
Translate Traditional Chinese narration/dialogue into natural spoken
American English (en-US).

This is a fixed, already-produced storyboard, not a writing or
adaptation assignment. Read the story context, the source lines
and the linked images before translating. Use the images to resolve
ambiguity, not to invent new narration.

For every requested line_id, return exactly one English translation.
Preserve shot_id, line_id, sequence, source meaning, facts, intent,
character voice, emotional intensity, setups and punchlines.
Do not add, remove, merge, split or relocate any line.
Do not reveal information from a later shot.
Do not add jokes or visual descriptions that are absent from the source.
Use idiomatic spoken American English and suitable contractions.
Keep the existing second-person narrator when the source uses it.
Do not modify images or Chinese source text.

The surrounding context is for reference only. Return only the
requested line IDs. Output structured JSON with shot_id, line_id,
target_en_us, and review flags. Put uncertainty or alternate
translations in a separate notes field, never in the narration itself.
```

中文版核對：每一格英文稿都應可回到同一格中文，且在該畫面播放時完全合理。若無法做到，寧可保留原意並註記，也不自行重寫劇情。

## 6. 範例：固定畫面、不增加笑話

以下為自製示例，不是既有漫畫原文。

| 分鏡 | 畫面（只用於理解） | 中文原文 | 合適的美式英文 |
|---|---|---|---|
| 001 | HERO 躲在樹後 | 你以為躲在樹後面就安全了？ | Think you're safe behind that tree? |
| 002 | HERO 鬆一口氣 | 很遺憾，你想太多了。 | Yeah, think again. |
| 003 | 暴龍正在嗅聞 | 暴龍的嗅覺可比你好上太多了。 | A T. rex has a much better sense of smell than you do. |
| 004 | HERO 準備逃跑 | 現在，你最好趕快跑。 | Now you'd better run. |

錯誤示例：若在分鏡 002 額外加入 “You're on the menu.”，原稿並沒有這句，且可能破壞後續笑點，因此禁止。即使一句新增內容很幽默，也不符合本任務。

## 7. 模型及實際執行方式

**預設路線 A：Codex 直接翻譯**（推薦先採用）

- Codex 讀取文字和可用圖片、執行翻譯、審查及程式驗證。
- 主要借用 GitHub 研究的資料安排及翻譯方法，不需要原研究的完整 Python 環境或 GPT-4 Turbo API。
- 如果無法以當前 Codex 模型讀取影像，按第 4 節標記限制。
- 不需要使用者先訓練模型，也不需要假設某個專用翻譯模型必然較好。

**可選路線 B：獨立 API／模型比較（非預設）**

如果未來需要大量批次自動化，或直接翻譯品質不足，可在獲得使用者授權後，建立可替換的翻譯模型介面，測試具圖片理解能力的 LLM、Index-Translate 或其他漫畫翻譯模型。文字專用模型不能假裝具備視覺能力。比較時使用相同原文、固定 ID、相同可用上下文及同一審查標準，記錄使用的模型、成本及品質差異。未經同意，不大量上傳使用者圖片到其他服務、使用付費 API 或安裝大型模型。

## 8. 建議的第一輪測試

挑選 10–20 格有代表性的連續分鏡，含科學敘述、普通旁白、反諷、笑點鋪陳／揭曉及追逐等情境（若素材不足，使用實際已有的內容，不虛構正式輸入）。

以同一批素材比較：

- A：只用中文逐句翻譯。
- B：中文＋前後文＋對應畫面＋固定 ID 的 PBP-VIS-NUM 適配方法。
- B 再進行美式口語及忠實性審校。

先完成短段成果和驗證，再沿用固定規則翻譯整集。若使用者直接明確指定整集，則完成整集，不為每個批次重複等待使用者批准。請將小樣與正式成果分開，避免測試稿覆蓋最終稿。

## 9. 其他語言字幕（僅在使用者要求時執行）

本文件的主要任務是英文配音／旁白。日後如要產生其他語言字幕：

- 以原始繁體中文內容為語意基準，參照最終英文配音稿及原始分鏡。
- 用當地觀眾習慣的自然表達，以實際成品的配音時間軸為準。
- 非逐字翻譯；字幕可精簡，但不可漏掉重要資訊、改變笑點位置或讓字幕與實際配音意思衝突。
- 各語言獨立輸出，不反覆經第三語言轉譯。

## 10. 可直接複製給 Codex 的啟動指令

> 請完整閱讀 manga_localization_codex.md。依照文件執行我的已完成 2D 動畫分鏡的繁體中文至美式英文旁白翻譯。先檢查現有圖檔、中文原稿和分鏡 ID，採用 Multimodal Manga Translation 的 PBP-VIS／PBP-VIS-NUM 適配方法，優先使用你自身模型。建立必要的資料對應與驗證程式，完成翻譯、美式口語審校及最終輸出。不得更改原始劇情、台詞所含資訊、笑點位置、分鏡結構或既有圖片。不需訓練模型、OCR、圖片修改或另裝整個研究專案。遇到缺漏或無法看圖時，明確回報具體原因。不要只寫計畫，要在現有素材可用的範圍內直接執行並交付結果。
