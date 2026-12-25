# deai_check EP1 de  (2026-12-26 00:44)

## 總覽
- PASS  tic_hits ≤ 999
- FAIL  tic_over_quota = 0
- PASS  repeat_over = 0
- PASS  cross = 0
- PASS  pause_short_ratio ≤ 60%
- PASS  opener_ratio ≤ 10%
- 行數 205（回放行 0 不計）、句數 429、tics 命中 8、超標行 1、集內重複片段 0、跨集 0＋片段 0（比對 無）、草稿撞到 0（無）、（停）短收尾 0/0、句首連接詞 8%、句長 sd 4.3

## tics 命中（全部，含未超標）
- de-A-001 [A/tier2] 「\bAlso\b」×2（quota 2）行 7, 12
- de-E-001 [E/tier1] 「(?i)\bnicht (?:nur |einfach |bloß )?[^.;!?]{1,30}, sondern\b」×2（quota 2）行 107, 133
- de-A-004 [A/tier2] 「\b[Dd]as heißt\b」×1（quota 1）行 72
- de-B-001 [B/tier2] 「\bGenau\b」×1（quota 1）行 9
- de-E-004 [E/tier1] 「(?i)\b(?:alles in allem|zusammenfassend|unterm Strich|die Moral von der Geschicht|das ist die Macht|und so endet)\b」×1（quota 0）行 198
- de-E-008 [E/tier1] 「(?i)\b(?:wahrhaft|unglaublich|atemberaubend|beeindruckend|ultimativ|ein Zeugnis|schlichtweg)\b」×1（quota 1）行 82

## 要改的行（1）
- 198 (EP1R-18-N06) Unterm Strich schuldest du dem Doc sogar noch Geld.
    - [E/tier1] 「(?i)\b(?:alles in allem|zusammenfassend|unterm Strich|die Moral von der Geschicht|das ist die Macht|und so endet)\b」本集第 1 行（quota 0）
