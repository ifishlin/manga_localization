# deai_check EP1 en  (2026-12-26 00:35)

## 總覽
- PASS  tic_hits ≤ 999
- FAIL  tic_over_quota = 0
- FAIL  repeat_over = 0
- PASS  cross = 0
- PASS  pause_short_ratio ≤ 60%
- FAIL  opener_ratio ≤ 10%
- 行數 205（回放行 0 不計）、句數 429、tics 命中 16、超標行 3、集內重複片段 1、跨集 0＋片段 0（比對 無）、草稿撞到 0（無）、（停）短收尾 11/46、句首連接詞 21%、句長 sd 5.4

## tics 命中（全部，含未超標）
- en-B-006 [B/tier2] 「\b[Rr]ight now\b」×3（quota 2）行 62, 72, 84
- en-A-005 [A/tier2] 「\b[Oo]f course\b」×2（quota 1）行 28, 115
- en-B-005 [B/tier2] 「\bevery single\b」×2（quota 1）行 8, 88
- en-A-001 [A/tier2] 「\b[Ww]hich means\b」×1（quota 1）行 94
- en-A-002 [A/tier2] 「\b[Tt]hat means\b」×1（quota 1）行 108
- en-A-004 [A/tier2] 「\b[Tt]urns out\b」×1（quota 1）行 52
- en-A-006 [A/tier2] 「\b[Ss]ure enough\b」×1（quota 1）行 189
- en-A-007 [A/tier2] 「\b[Jj]ust like that\b」×1（quota 1）行 166
- en-B-001 [B/tier3] 「\bplain as day\b」×1（quota 1）行 98
- en-B-002 [B/tier3] 「\bclear as day\b」×1（quota 1）行 88
- en-B-003 [B/tier3] 「\boff the charts\b」×1（quota 1）行 82
- en-B-004 [B/tier3] 「\bnot even close\b」×1（quota 1）行 115

## 節奏（C 類）
- 句首連接詞 90/429 = 21% > 10%（行 1, 2, 3, 8, 10, 11, 12, 14, 21, 24, 26, 27, 28, 29, 41, 42, 43, 44, 45, 47, 49, 50, 53, 55, 66, 67, 68, 69, 72, 74, 75, 76, 77, 79, 81, 84, 85, 86, 94, 95, 96, 98, 100, 105, 108, 109, 111, 112, 114, 116, 118, 121, 123, 124, 125, 127, 128, 129, 132, 135, 141, 146, 150, 151, 152, 159, 160, 163, 164, 166, 172, 174, 175, 177, 180, 184, 185, 186, 190, 191, 194, 196, 199, 202, 203, 205）

## 要改的行（6）
- 54 (EP1R-06-06r) Luckily, there's a big moss-covered rock right next to you. Flat, cool, and just the right size. For the first time today, you think maybe this job isn't so bad.
    - [B/集內重複] 「right next to」本集第 2 次，共 4 次
- 73 (EP1R-09-01) You look down. Right next to your shoe, there's a footprint. Three toes, and it's about as long as your leg.
    - [B/集內重複] 「right next to」本集第 3 次，共 4 次
- 84 (c74f09a) And right now, it's staring you right in the eye.
    - [B/tier2] 「\b[Rr]ight now\b」本集第 3 行（quota 2）
- 87 (EP1R-09-13d) As for the survival guide, the first page says just two words: "Run away." Too bad it's sitting on a table back in the lab, right next to your water bottle.
    - [B/集內重複] 「right next to」本集第 4 次，共 4 次
- 88 (EP1R-09-14) It opens its huge jaws, and you can see every single tooth, clear as day.
    - [B/tier2] 「\bevery single\b」本集第 2 行（quota 1）
- 115 (EP1R-12-17d) Of course, body shape matters too. Same weight, but put a person and a cheetah side by side and it's not even close. (pause)
    - [A/tier2] 「\b[Oo]f course\b」本集第 2 行（quota 1）
