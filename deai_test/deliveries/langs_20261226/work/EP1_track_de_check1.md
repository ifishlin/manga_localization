# deai_check EP1 de  (2026-12-26 00:35)

## 總覽
- PASS  tic_hits ≤ 999
- FAIL  tic_over_quota = 0
- PASS  repeat_over = 0
- PASS  cross = 0
- PASS  pause_short_ratio ≤ 60%
- FAIL  opener_ratio ≤ 10%
- 行數 187（回放行 0 不計）、句數 390、tics 命中 7、超標行 3、集內重複片段 0、跨集 0＋片段 0（比對 無）、草稿撞到 0（無）、（停）短收尾 18/39、句首連接詞 10%、句長 sd 3.1

## tics 命中（全部，含未超標）
- de-A-001 [A/tier2] 「\bAlso\b」×4（quota 2）行 12, 24, 28, 129
- de-E-001 [E/tier1] 「(?i)\bnicht (?:nur |einfach |bloß )?[^.;!?]{1,30}, sondern\b」×2（quota 2）行 30, 133
- de-E-004 [E/tier1] 「(?i)\b(?:alles in allem|zusammenfassend|unterm Strich|die Moral von der Geschicht|das ist die Macht|und so endet)\b」×1（quota 0）行 198

## 節奏（C 類）
- 句首連接詞 40/390 = 10% > 10%（行 1, 3, 5, 10, 12, 14, 16, 24, 26, 27, 28, 29, 36, 43, 44, 50, 53, 55, 68, 79, 84, 87, 96, 98, 100, 116, 119, 127, 128, 129, 140, 150, 168, 175, 177, 194, 195, 199）

## 要改的行（3）
- 28 (c47d2a5) Doch seine Beine tragen nur viermal so viel, er wiegt aber achtmal so viel. Die Beine halten nicht. Also kein Tempo.
    - [A/tier2] 「\bAlso\b」本集第 3 行（quota 2）
- 129 (c0a31e6) Also in den Wald. Der sieht wenigstens weniger nach Restaurant aus.
    - [A/tier2] 「\bAlso\b」本集第 4 行（quota 2）
- 198 (EP1R-18-N06) Unterm Strich schuldest du dem Doc Geld.
    - [E/tier1] 「(?i)\b(?:alles in allem|zusammenfassend|unterm Strich|die Moral von der Geschicht|das ist die Macht|und so endet)\b」本集第 1 行（quota 0）
