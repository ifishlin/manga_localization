# 多語言字幕在地化 Pipeline（Multilingual Subtitle Localization）
## Codex 執行規格｜繁體中文旁白 → 各國語言字幕

版本：1.0  
適用：已完成的漫畫式／2D 動畫影片，具有繁體中文原始旁白及最終配音（預設為美式英文）。  
搭配文件：`manga_localization_codex.md`、`netflix_guidelines_integration.md`。  
本文件可獨立執行，不要求重新翻譯已完成的英文配音。

---

## 0. 給 Codex 的任務說明

**閱讀本文件，檢查既有專案，直接實作並執行字幕翻譯、審校及輸出，不只提供計畫。**

1. 以繁體中文原稿為各外語字幕的主要語意來源，不將英文翻譯當作唯一中介語言。
2. 參考最終配音文字及實際影片時間軸，確保各語言字幕與觀眾聽到、看到的內容一致。
3. 優先使用 Codex 自身模型，並用程式完成機械性驗證；不要求新模型、訓練資料或付費翻譯 API。
4. 只產生使用者要求的目標語言。保留原始旁白、分鏡及音影片，輸出另存。
5. 字幕不需要與原始旁白逐字或逐行對應；允許適度精簡、重新分段及在地化，但不得改變故事內容及笑點揭曉的位置。
6. 若缺少最終音訊或可靠時間軸，完成可執行的翻譯草稿及模板，將字幕時序標記為待確認，不得假造已完成音畫同步的 SRT。

## 1. 整體流程

```text
繁體中文原始旁白
        ↓
① 讀完整故事 → ② 共用原文模板及術語表
        ↓
③ 確認最終配音及實際影片時間軸
        ↓
④ 各語言直接從中文翻譯
        ↓
⑤ 各目標市場語言在地化
        ↓
⑥ 字幕精簡與重新分段
        ↓
⑦ Netflix 各語言字幕規範檢查
        ↓
⑧ 語意、語言、時間軸品質審查
        ↓
⑨ 定向修正與重新驗證
        ↓
⑩ 輸出每種語言獨立 SRT／VTT
```

語言之間應為平行關係，例如：

```text
                      中文原文＋故事語境
           ┌──────────┼──────────┐
           ↓          ↓          ↓
         德文        日文        西班牙文
         de-DE       ja-JP       es-419
           ↓          ↓          ↓
        德文規範    日文規範    拉美西文規範
           ↓          ↓          ↓
         SRT          SRT        SRT
```

上方語言僅為範例，不是指定要製作的語言清單。字幕可使用不同數量的文字事件，但共享同一版影片、原始故事與實際影音時間軸。

## 2. 輸入資料

| 資料 | 必要性 | 用途 |
|---|---|---|
| 中文原始旁白（含原有 ID／順序） | 必須 | 各目標語言的語意基準 |
| 目標語言及地區（BCP 47 或可辨識的語言名稱） | 必須 | 確定語言及文化規範；例如 es-419 或 es-ES |
| 漫畫圖片及上下文 | 選用／必要時參考 | 消除反諷、視覺笑點及指涉歧義；不用另畫圖片 |
| 最終配音稿 | 強烈建議 | 核對實際播放內容，確認無實質語意衝突 |
| 最終影片／音訊及可靠的時間戳 | 最終字幕必須 | 對齊真實配音、畫面、停頓及笑點 |
| 影片幀率與總長度 | 如可取得 | 驗證時間軸；不可假定為固定 fps |
| 專案術語表、旁白風格 | 選用 | 維持跨語言、跨集一致性 |

沿用現有 JSON、CSV、Markdown 或其他專案格式，無須使用者重新整理。若 ID 缺失，建立獨立對應表，不修改原稿。

## 3. 外部參考資料與用途

| 資料／工具 | 角色 |
|---|---|
| Codex／GPT | 主要翻譯模型、在地化、語意審校、實作驗證程式 |
| [Multimodal Manga Translation](https://github.com/plippmann/multimodal-manga-translation) | 必要時使用原有漫畫圖片與上下文理解，不必安裝 OCR 或研究環境 |
| [Target Market Localizer](https://github.com/SavrinaYu/target-market-localizer) | 參考其文化與語言在地化原則；非所有語言均有專屬規則，須依目標語言補足 |
| [Humanizer](https://github.com/blader/humanizer) | 選用；只改善不自然措辭，不強制改寫，也不授權新增、刪除或移動原意 |
| [Netflix Timed Text Style Guide 索引](https://partnerhelp.netflixstudios.com/hc/en-us/sections/22463232153235-Timed-Text-Style-Guides) | 查閱每種目標語言的字幕規則 |
| [Netflix 字幕通用規範](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements) | 時長、行數、換行、術語及通用可讀性 |
| [Netflix 字幕時間軸指南](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines) | 影音對齊、畫面切換與笑點揭曉時間 |
| [Netflix 字幕模板指南](https://partnerhelp.netflixstudios.com/hc/en-us/articles/219375728-Timed-Text-Style-Guide-Subtitle-Templates) | 共用模板、上下文註釋、術語及文化轉譯注意事項 |

首次建立流程或新增語言時查閱適用文件，記錄文件網址、查閱日期、目標地區及實際採用規則。無網路時可以依既存規範完成草稿，但不得假裝已查閱最新版本。

這是借鑑業界規範，而非 Netflix 認證或正式平台交付。沒有必要下載 Netflix 字幕語料庫、影片或另訓練翻譯模型。

---

## 4. 十個執行步驟

### ① Context Understanding：理解完整故事

- 先閱讀整集中文旁白，理解角色、科學或歷史事實、事件、因果關係，以及幽默、反諷、鋪陳和揭曉位置。
- 若語境不足，查看該段原有的漫畫圖片／已確認前後文。沒有圖片或模型無法讀取時，標註尚未做視覺檢查。
- 不以理解畫面為由新增原文未說出的資訊，不改變劇情。

### ② Translation Template：建立共同翻譯模板

建立或沿用 `subtitle_master.json`／CSV，將原稿、配音稿及時序對應。必要欄位如下：

| 欄位 | 定義 |
|---|---|
| `shot_id` | 原始漫畫畫格／分鏡 ID |
| `line_id` | 原始旁白單位 ID，保存順序與前導零 |
| `source_zh` | 不改動的中文原文 |
| `final_audio_text` | 最終配音所說的內容；若尚無完成稿，標記為未確認 |
| `audio_language` | 影片真正的配音語言 |
| `start_ms`、`end_ms` | 實際音訊對應時間；缺失時使用 null |
| `timing_status` | VERIFIED、ESTIMATED 或 PENDING |
| `context_notes` | 情境、反諷、雙關語、文化參照及專業術語 |
| `reveal_not_before_ms` | 若有重要揭曉，記錄最早可顯示的時間；未知時不要瞎填 |

另建立 `glossary.csv` 或沿用既有術語表，例如人物、地名、恐龍、道具及專業名詞各語言標準譯名。保留原文數值、單位及專有名詞的實際含義，不任意換成在地事物。

### ③ Audio Alignment：建立實際時間軸

- 若已有可靠 TTS 字詞時間戳、剪輯時間軸、每段旁白音檔長度或編輯完成的字幕／轉錄，優先沿用並驗證與最終影片版本相符。
- 若只有最終音訊，可依已知配音稿進行對齊或使用既有轉錄／forced alignment 工具，再檢查差異；ASR 可能聽錯專業名詞，不能將辨識結果自動當作權威原文。
- 若每個畫格已有固定播放時段，仍須確認旁白實際在何時出現，不能直接把整個畫格的時長當成台詞時長。
- 若目前只有預估時間，可以先做草稿，但清楚標示 ESTIMATED；若沒有可靠時間資訊，標為 PENDING，不產生宣稱可直接上傳的正式字幕。
- 最終英文配音若與中文語意內容有重要衝突，列出該行證據，先在既有翻譯流程處理差異；不可讓字幕擅自說出另一個故事。

### ④ Direct Translation：各語言直接翻譯

逐一對每個要求的語言執行：

1. 使用中文原文、上下文、術語表翻譯；英文最終配音作為參照，而不是唯一翻譯來源。
2. 每段保留原始劇情資訊、人稱、重要事實、語氣與笑點。不同語言不必沿用相同語序。
3. 按完整句子／語意段落翻譯，必要時參考前後行，但不把下一畫面的資訊提前。
4. 保留一份未精簡的忠實翻譯草稿，供後續比較，不直接以字幕字數為由刪掉重要資訊。

特殊情況：若使用者同時要英文配音影片的英文字幕（en-US／CC），優先以該英文錄音的實際文字為基礎製作，盡量匹配語音；不能單純從中文再翻一份不同的英文字幕。

### ⑤ Localization：目標語言在地化

- 各語言獨立選擇自然的在地用語、語序、慣用語、稱謂及標點。
- 德文不必像英文，日文不必模仿中文句型，西班牙文須依指定地域版本。
- 保持情緒強度及幽默方式。等效的文化表達可以使用，但不能任意替換故事地點、角色、物件及事實。
- 模糊詞句或難以翻譯的雙關語，使用最佳忠實表達並另行記錄取捨；不增加原文沒有的笑話。
- Humanizer 等工具若使用，只能針對真的不自然的表達做有限潤飾；其通用文章改寫規則及刪減／重組策略不得凌駕原意及字幕時序。

### ⑥ Condensation：字幕精簡與分段

配音稿與字幕不是同一份交付物。

- 字幕可省略不影響內容的填充語、冗餘或非關鍵重複，優先留下事件、因果、專業事實、情緒及笑點。
- 可把一段旁白拆成多個字幕事件，也可在時間及語意允許時把連續的相鄰語句放在同一字幕事件；不改動旁白本身。
- 合併字幕事件不能提前揭示後半段才出現的資訊，或影響畫面切換、語音及閱讀節奏。
- 每個字幕事件保存其對應的 `source_line_ids`；不同語言可有不同的字幕事件數量。
- 在自然語法斷點換行，保留完整詞組，避免破壞可讀性。
- 先改善文字與分段，再依實際影片時間及語言規則調整時序；無法兼顧時標記審查，而不是捨棄核心資訊。

### ⑦ Netflix Language Guidelines：套用各地字幕規則

為每個語言／地區建立獨立規則設定（例如 `subtitle_rules/de-DE.json`），記錄：

- 官方參考網址、日期及地區版本。
- 每行字元上限、最多行數。
- 成人／兒童節目的每秒字元限制及正確的文字計算方式。
- 最短／最長字幕顯示時間、標點、換行、幀間隔及特定語言排序等要求。
- 實際採用的節目類型與目標市場；若不確定，清楚標記假設並允許調整。

Netflix 通用指南可參考每個字幕事件最多兩行、顯示時間 5/6 至 7 秒；但語言特定規則可能另有規定。美式英文的數值不能直接套用到德文、日文或其他語言。以已確認的目標語言版本為準，不可用目標語言未知的限制冒充官方規範。

SRT／VTT 是本 YouTube 流程的工作與交付格式，不要求輸出 Netflix 專用的交付格式。

### ⑧ QA Review：獨立品質審查

進行單獨的 reviewer pass，對比原始中文、最終配音、該語言完整譯文、精簡後字幕與時間軸。

| 項目 | 判斷標準 |
|---|---|
| 語意忠實 | 重要資訊、人物、動作、邏輯關係、數字都正確 |
| 在地自然度 | 像目標地區母語者會使用的字幕文字 |
| 幽默／反諷 | 功能及笑點保留，沒有新增或提前揭露 |
| 完整性 | 所有應翻譯的原文均可追溯；合法精簡有記錄 |
| 影音一致性 | 內容與播放時的配音及漫畫畫面一致 |
| 閱讀流暢度 | 文字清楚、適度精簡、換行合理、顯示時間充足 |
| 語言規範 | 符合該語言的術語、讀速、行長及時間規則 |

語意、資訊、笑點及影音同步若仍有重要問題，標記 `REVIEW_REQUIRED`。AI 審校是品質輔助，不等同母語人士實際審查。

### ⑨ Revision and Validation：修正與程式驗證

定向修正有問題的事件，不重寫原本已合格的字幕。建立或沿用驗證程式（例如 `validate_subtitles.py`）檢查：

- SRT／VTT 格式合法、UTF-8 編碼、時碼可解析、序號及順序合理。
- 起點先於終點、時間非負、各字幕事件不非法重疊、不超過影片長度。
- 顯示時長、每行字元、行數、讀速及適用的事件間隔符合各語言設定。
- 字幕可追溯至原始旁白 ID，重要原文不漏譯，必要的重複或精簡有說明。
- 在可能範圍內檢查 `reveal_not_before_ms`，不得讓笑點提早出現。
- 術語及標點與目標語言一致。
- 原始中文、英文配音及影音檔未被修改。

程式可以檢查結構與技術規則，但不能證明幽默、語意及母語自然度；後三者應由第 ⑧ 步進行語言審查。

對失敗項目再修正，原則上最多三輪；仍未解決的事件保留最佳忠實版本、明確標記風險及不足。具備最終影音及播放器時，額外進行播映檢查；不能播放時報告尚未實測。

### ⑩ Export：交付

只輸出使用者指定的語言。建議檔名及結構：

```text
localization_output/
  subtitle_master.json
  glossary.csv
  subtitle_rules/
    de-DE.json
    ja-JP.json
  subtitles/
    de-DE.srt
    ja-JP.srt
  subtitle_review.csv
  subtitle_manifest.json
  subtitle_validation_report.md
  validate_subtitles.py
```

每種語言獨立一個可用的 UTF-8 SRT；若需要 VTT，從同一 verified cue set 輸出。字幕正文不含譯者備註、評分、原文或額外語音指令。

在 `subtitle_manifest.json` 保存每種語言的 subtitle ID、對應的原始 line IDs、起訖時間、最終文字、審校狀態、影片版本及所採用的語言規則。文字草稿與正式時間同步字幕分開存放。

---

## 5. Codex 翻譯提示詞範本

```text
You are a professional audiovisual subtitle localizer.
Create subtitles in the requested language and locale.

Use the Traditional Chinese source narration as the main reference
for meaning and creative intent. Use the final recorded narration,
visual context where relevant, and the verified video timeline
to ensure the subtitles match the actual viewing experience.
Do not translate only from an intermediate English subtitle file.

Preserve plot, factual details, narrative perspective, emotional
register, humor, and the timing of reveals. Use idiomatic written
language for the target audience. Concision is encouraged only when
it does not remove important meaning.

Subtitle segmentation may differ from the original narration lines.
Keep source_line_ids for traceability. Never reveal later information
before its audio or visual reveal. Do not modify the source narration,
recorded audio, storyboard, or images.

Apply the documented target-locale timed-text constraints. If actual
timing or a language-specific rule is missing, report that limitation
rather than inventing it. Output structured cues, then validate and
export only the requested language files.
```

## 6. 範例：語意相同，字幕不必逐字

以下為自製例子，並非正式字幕檔或實際時間戳。

中文旁白：這時候的你終於意識到，自己剛剛做了一個非常愚蠢的決定。

英文配音：And that's when you realize you've just made a really stupid decision.

| 語言 | 可用的精簡字幕示例 |
|---|---|
| 英文 | You just made a really stupid decision. |
| 德文 | Jetzt merkst du: Das war eine richtig dumme Entscheidung. |
| 日文 | ここでようやく、とんでもなく愚かな判断だったと気づく。 |
| 西班牙文 | Ahora te das cuenta: acabas de tomar una decisión muy tonta. |

上例要點：字幕可以不同字數、語序和分段，但必須忠實保留該段意思；若上例的精簡英文遺漏了特定語境中的「終於意識到」，就應保留相應表達。若製作的是英文配音的同語言 CC，則應更貼近完整英文配音，而非預設使用最精簡版本。

## 7. 建議初次整合測試

挑選一段 10–20 格實際漫畫或若干連續旁白，採用使用者要求的一至兩個語言測試。覆蓋一般敘述、科學術語、情緒句、視覺笑點、語意歧義及長字幕，若素材沒有某類內容則不虛構正式原文。

第一輪輸出：中文對照、各語言譯文、字幕事件、品質審查及可執行驗證結果。已具可靠時間軸時，輸出可播放測試的 SRT；無時間軸時交付文字草稿。確認規則可用之後，遵照同一設定完成要求的整集與語言，不為每個批次重複請求批准。

## 8. 直接交給 Codex 的啟動指令

> 請完整閱讀 multilingual_subtitle_localization_codex.md，並參照已存在的 Manga Localization 與 Netflix 整合文件。建立並執行我的漫畫動畫多語言字幕流程，以繁體中文旁白為各目標語言的語意來源，參考最終實際配音、漫畫情境及可靠的影片時間軸。各語言獨立翻譯、在地化、精簡、分段及審校；依對應 Netflix 語言指南驗證字幕長度、讀速、時間與笑點位置。保留原始旁白、圖片與故事，不要經英文字幕反覆轉譯，不需要訓練新模型或使用外部付費翻譯 API。輸出我指定語言的獨立 SRT／VTT、對應表、術語表、審查與驗證報告。缺少實際時間軸時先完成文字草稿，不假裝已同步。請直接執行現有素材可完成的工作，不只提供計畫。
