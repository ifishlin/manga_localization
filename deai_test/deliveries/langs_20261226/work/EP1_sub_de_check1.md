# deai_check EP1 de  (2026-12-26 00:35)

## 總覽
- PASS  tic_hits ≤ 999
- FAIL  tic_over_quota = 0
- FAIL  repeat_over = 0
- PASS  cross = 0
- PASS  pause_short_ratio ≤ 60%
- FAIL  opener_ratio ≤ 10%
- 行數 205（回放行 0 不計）、句數 429、tics 命中 19、超標行 12、集內重複片段 2、跨集 0＋片段 0（比對 無）、草稿撞到 0（無）、（停）短收尾 0/0、句首連接詞 19%、句長 sd 4.3

## tics 命中（全部，含未超標）
- de-A-001 [A/tier2] 「\bAlso\b」×10（quota 2）行 7, 12, 24, 45, 81, 85, 125, 129, 137, 172
- de-B-001 [B/tier2] 「\bGenau\b」×3（quota 1）行 9, 13, 71
- de-A-004 [A/tier2] 「\b[Dd]as heißt\b」×2（quota 1）行 72, 108
- de-E-001 [E/tier1] 「(?i)\bnicht (?:nur |einfach |bloß )?[^.;!?]{1,30}, sondern\b」×2（quota 2）行 107, 133
- de-E-004 [E/tier1] 「(?i)\b(?:alles in allem|zusammenfassend|unterm Strich|die Moral von der Geschicht|das ist die Macht|und so endet)\b」×1（quota 0）行 198
- de-E-008 [E/tier1] 「(?i)\b(?:wahrhaft|unglaublich|atemberaubend|beeindruckend|ultimativ|ein Zeugnis|schlichtweg)\b」×1（quota 1）行 82

## 節奏（C 類）
- 句首連接詞 81/429 = 19% > 10%（行 1, 2, 3, 5, 8, 11, 12, 14, 16, 21, 24, 26, 27, 28, 29, 43, 44, 45, 47, 49, 50, 53, 55, 66, 67, 68, 69, 74, 75, 76, 79, 81, 82, 84, 85, 87, 96, 98, 100, 105, 107, 108, 111, 116, 119, 124, 125, 127, 129, 132, 137, 140, 150, 151, 152, 158, 159, 160, 164, 166, 168, 170, 172, 174, 175, 177, 180, 184, 185, 190, 191, 194, 196, 199, 202, 203）

## 要改的行（17）
- 13 (EP1R-02-N06) Genau da leuchtet dein Handy auf. Eine Nachricht vom Doc: "Wieder Arbeit für dich! Super Stundenlohn." "Denk an den Elektroschocker!"
    - [B/tier2] 「\bGenau\b」本集第 2 行（quota 1）
- 24 (EP1R-04-04f) Also zeichnet der Doc eine lange Zeitleiste an die Tafel.
    - [A/tier2] 「\bAlso\b」本集第 3 行（quota 2）
- 45 (EP1R-04-18f) Aber die Maschine reagiert nicht. Also haut der Doc kräftig drauf.
    - [A/tier2] 「\bAlso\b」本集第 4 行（quota 2）
- 71 (EP1R-08-11d) Genau hier wurde 1902 das erste T.-rex-Skelett ausgegraben.
    - [B/tier2] 「\bGenau\b」本集第 3 行（quota 1）
- 81 (EP1R-09-08) Tipp eins: Versteck dich. Also kriechst du in die Farne, aber dein Hintern guckt noch raus.
    - [A/tier2] 「\bAlso\b」本集第 5 行（quota 2）
- 85 (EP1R-09-11) Tipp drei: Ab auf einen Baum! Also kletterst du auf den nächstbesten.
    - [A/tier2] 「\bAlso\b」本集第 6 行（quota 2）
- 108 (c7ef3d7) Aber wie viel ein Knochen trägt, hängt nur von seiner Dicke ab. Er wird also nur viermal so stark. Das heißt: Jeder Knochen muss doppelt so viel tragen.
    - [A/tier2] 「\b[Dd]as heißt\b」本集第 2 行（quota 1）
- 113 (EP1R-12-16) Das Ergebnis: Die Kleinsten sind langsam, die Größten auch. Am schnellsten sind die mit genau der richtigen Größe.
    - [B/集內重複] 「genau der richtigen größe」本集第 2 次，共 3 次
- 124 (EP1R-12-26d) Aber egal, welche Antwort stimmt, eins ist sicher: Ein T. rex beschleunigt langsam und kommt noch langsamer um die Kurve. Wer flott zu Fuß ist, hat echte Chancen, ihn mit einem Haken abzuschütteln.
    - [B/集內重複] 「um die kurve」本集第 2 次，共 4 次
- 125 (EP1R-12-28) Also, der T. rex von eben: Nicht, dass er dich nicht jagen wollte. Er konnte einfach nicht.
    - [A/tier2] 「\bAlso\b」本集第 7 行（quota 2）
- 129 (c0a31e6) Also gehst du in den Wald. Na ja, da sieht's wenigstens nicht so nach Restaurant aus.
    - [A/tier2] 「\bAlso\b」本集第 8 行（quota 2）
- 133 (EP1R-13-05f) Dir fällt ein, was der Doc noch sagte, als du gerade gegähnt hast: Am schnellsten ist nicht das größte Tier, sondern eins mit genau der richtigen Größe.
    - [B/集內重複] 「genau der richtigen größe」本集第 3 次，共 3 次
- 137 (EP1R-14-02d) Er schafft etwa 24 bis 32 km/h. Also ungefähr so schnell wie du.
    - [A/tier2] 「\bAlso\b」本集第 9 行（quota 2）
- 171 (EP1R-16-05) Diesmal ist von dem, was der Doc sagte, wohl ein bisschen hängen geblieben: Je schneller man rennt, desto schwerer kommt man um die Kurve.
    - [B/集內重複] 「um die kurve」本集第 3 次，共 4 次
- 172 (EP1R-16-06) Also schlägst du plötzlich einen Haken, und der T. rex rauscht vorbei.
    - [A/tier2] 「\bAlso\b」本集第 10 行（quota 2）
- 173 (EP1R-16-07d) Noch ein Haken, und er rauscht schon wieder vorbei. Bei 53 km/h kommt er einfach nicht um die Kurve.
    - [B/集內重複] 「um die kurve」本集第 4 次，共 4 次
- 198 (EP1R-18-N06) Unterm Strich schuldest du dem Doc sogar noch Geld.
    - [E/tier1] 「(?i)\b(?:alles in allem|zusammenfassend|unterm Strich|die Moral von der Geschicht|das ist die Macht|und so endet)\b」本集第 1 行（quota 0）
