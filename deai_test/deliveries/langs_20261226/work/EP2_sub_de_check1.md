# deai_check EP2 de  (2026-12-26 00:35)

## 總覽
- PASS  tic_hits ≤ 999
- FAIL  tic_over_quota = 0
- FAIL  repeat_over = 0
- PASS  cross = 0
- PASS  pause_short_ratio ≤ 60%
- FAIL  opener_ratio ≤ 10%
- 行數 207（回放行 0 不計）、句數 323、tics 命中 13、超標行 6、集內重複片段 3、跨集 0＋片段 0（比對 無）、草稿撞到 0（無）、（停）短收尾 0/0、句首連接詞 17%、句長 sd 4.9

## tics 命中（全部，含未超標）
- de-A-001 [A/tier2] 「\bAlso\b」×7（quota 2）行 14, 59, 95, 111, 143, 164, 203
- de-A-003 [A/tier2] 「\b[Tt]atsächlich\b」×2（quota 1）行 23, 192
- de-A-004 [A/tier2] 「\b[Dd]as heißt\b」×1（quota 1）行 18
- de-B-001 [B/tier2] 「\bGenau\b」×1（quota 1）行 141
- de-B-002 [B/tier2] 「\bund zwar\b」×1（quota 1）行 173
- de-E-008 [E/tier1] 「(?i)\b(?:wahrhaft|unglaublich|atemberaubend|beeindruckend|ultimativ|ein Zeugnis|schlichtweg)\b」×1（quota 1）行 86

## 節奏（C 類）
- 句首連接詞 54/323 = 17% > 10%（行 2, 3, 10, 12, 13, 14, 20, 21, 23, 24, 26, 28, 30, 33, 36, 42, 43, 46, 59, 61, 66, 70, 71, 78, 82, 86, 91, 95, 99, 106, 111, 112, 116, 120, 125, 135, 136, 137, 139, 143, 153, 154, 155, 164, 170, 174, 181, 191, 194, 198, 199, 202, 203）

## 要改的行（12）
- 48 (S04-8) Nein, falsch. Der Doc will doch den Stern da oben am Himmel.
    - [B/集內重複] 「stern da oben」本集第 2 次，共 3 次
- 64 (S05-10) Der Stern da oben leuchtet noch heller.
    - [B/集內重複] 「stern da oben」本集第 3 次，共 3 次
- 95 (S08-1) Also rennst du zurück und kramst es aus deinem Rucksack.
    - [A/tier2] 「\bAlso\b」本集第 3 行（quota 2）
- 103 (S08-8) Drittens: Sie heizen den ganzen Himmel auf wie einen Backofen auf höchster Stufe, und die Wälder fangen Feuer.
    - [B/集內重複] 「den ganzen himmel」本集第 2 次，共 3 次
- 111 (S09-2a) Also stopfst du das Handbuch zurück in den Rucksack und willst gerade den Knopf herauskramen.
    - [A/tier2] 「\bAlso\b」本集第 4 行（quota 2）
- 125 (c4fa9da) Wenn sie unten ankommen, sind sie schon nicht mehr heiß. Aber Hunderte Millionen davon glühen gleichzeitig am Himmel und heizen den ganzen Himmel auf wie einen Backofen auf höchster Stufe.
    - [B/集內重複] 「den ganzen himmel」本集第 3 次，共 3 次
- 143 (c4f8673) Ihre Beine sind wie Säulen. Sie stampfen dicht an euch vorbei und stehen genau zwischen euch und dem T. rex. Also macht der T. rex kehrt und läuft davon.
    - [A/tier2] 「\bAlso\b」本集第 5 行（quota 2）
- 164 (S12-8b) Nichts passiert. Also bleibt dir nur eins: draufhauen.
    - [A/tier2] 「\bAlso\b」本集第 6 行（quota 2）
- 183 (S13-13) Die Schicht, die dieser Tag hinterlässt, kannst du heute noch sehen: in Hell Creek, ganz oben im Gestein.
    - [B/集內重複] 「in hell creek」本集第 2 次，共 3 次
- 185 (S13-15a) Sehr, sehr viel später graben Leute in Hell Creek ein Fossil aus: einen Nanotyrannus und einen Triceratops, ineinander verkeilt und im selben Gesteinsblock begraben.
    - [B/集內重複] 「in hell creek」本集第 3 次，共 3 次
- 192 (S14-3) Tatsächlich hatten ihn schon 1978 ein paar Leute gefunden, die in Mexiko nach Erdöl suchten.
    - [A/tier2] 「\b[Tt]atsächlich\b」本集第 2 行（quota 1）
- 203 (S15-3) Und das Geld? Der Doc sagt, diesmal war es kein Nebenjob, sondern die Gegenleistung dafür, dass du die Zeitmaschine leihen durftest. Also: kein Geld.
    - [A/tier2] 「\bAlso\b」本集第 7 行（quota 2）
