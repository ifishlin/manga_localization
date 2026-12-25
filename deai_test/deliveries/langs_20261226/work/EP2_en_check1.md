# deai_check EP2 en  (2026-12-26 00:35)

## 總覽
- PASS  tic_hits ≤ 999
- FAIL  tic_over_quota = 0
- FAIL  repeat_over = 0
- PASS  cross = 0
- PASS  pause_short_ratio ≤ 60%
- FAIL  opener_ratio ≤ 10%
- 行數 207（回放行 0 不計）、句數 320、tics 命中 11、超標行 3、集內重複片段 4、跨集 0＋片段 0（比對 ['EP1']）、草稿撞到 0（無）、（停）短收尾 7/28、句首連接詞 19%、句長 sd 6.1

## tics 命中（全部，含未超標）
- en-B-006 [B/tier2] 「\b[Rr]ight now\b」×3（quota 2）行 1, 94, 177
- en-A-007 [A/tier2] 「\b[Jj]ust like that\b」×2（quota 1）行 13, 126
- en-B-007 [B/tier2] 「\b[Nn]o choice but\b」×2（quota 1）行 14, 118
- en-A-004 [A/tier2] 「\b[Tt]urns out\b」×1（quota 1）行 192
- en-A-005 [A/tier2] 「\b[Oo]f course\b」×1（quota 1）行 202
- en-B-005 [B/tier2] 「\bevery single\b」×1（quota 1）行 124
- en-E-008 [E/tier1] 「(?i)\b(?:truly|incredibly|remarkable|astonishing|mind-blowing|jaw-dropping|unbelievable|staggering|a testament to|game-changer|the ultimate|nothing short of)\b」×1（quota 1）行 86

## 節奏（C 類）
- 句首連接詞 60/320 = 19% > 10%（行 2, 10, 12, 14, 15, 20, 21, 23, 24, 26, 29, 30, 33, 36, 42, 46, 59, 61, 66, 70, 71, 78, 86, 91, 93, 95, 99, 106, 111, 112, 116, 118, 120, 125, 126, 127, 137, 139, 143, 153, 154, 155, 164, 170, 174, 177, 183, 189, 191, 194, 198, 199, 202, 203, 205, 206）

## 要改的行（11）
- 13 (S01-4) Just like that, without your student ID, you can't even get lunch at the school cafeteria.
    - [B/集內重複] 「your student id」本集第 2 次，共 3 次
- 102 (S08-7) Number two: tiny glass beads will fall from the sky.
    - [B/集內重複] 「tiny glass beads」本集第 2 次，共 3 次
- 118 (S10-4) So you've got no choice but to chase it. The ground's still shaking, and you're stumbling all over the place.
    - [B/tier2] 「\b[Nn]o choice but\b」本集第 2 行（quota 1）
- 122 (S11-1) the sky starts raining tiny glass beads.
    - [B/集內重複] 「tiny glass beads」本集第 3 次，共 3 次
- 126 (c4fa9da) And just like that, the forests catch fire, one patch after another.
    - [A/tier2] 「\b[Jj]ust like that\b」本集第 2 行（quota 1）
- 177 (S13-9) So right now, your best bet is a mountainous tropical island near the equator. There's still a little rain there, and still some clean water.
    - [B/tier2] 「\b[Rr]ight now\b」本集第 3 行（quota 2）
- 179 (S13-11) In the end, about three-quarters of all life on Earth disappears.
    - [B/集內重複] 「life on earth」本集第 2 次，共 3 次
- 182 (S13-12) This is the biggest turning point in the history of life on Earth: the age of dinosaurs ends, and the age of mammals begins.
    - [B/集內重複] 「life on earth」本集第 3 次，共 3 次
- 183 (S13-13) And the layer of dirt this day left behind? You can still see it today in Hell Creek, right at the top of the rocks.
    - [B/集內重複] 「in hell creek」本集第 2 次，共 3 次
- 185 (S13-15a) A long, long time later, people dig up a fossil in Hell Creek: a Nanotyrannus and a Triceratops, tangled together, buried in the same block of rock.
    - [B/集內重複] 「in hell creek」本集第 3 次，共 3 次
- 202 (S15-2) And of course, you dig out your student ID.
    - [B/集內重複] 「your student id」本集第 3 次，共 3 次
