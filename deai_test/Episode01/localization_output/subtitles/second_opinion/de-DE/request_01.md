You are a native German (de-DE) subtitle editor and fluent in Traditional Chinese. You are giving a
second opinion on subtitles written by someone else. Do not use any tools or files: everything you
need is below.

Context: a comic-style science-comedy video. The original narration is Chinese; the video is dubbed
in English; these subtitles are shown on the English-dubbed video. Subtitles may condense and
localize, but facts, numbers, plot and the timing of jokes must match the Chinese, and they must not
contradict the English audio.

Limits for de-DE: max 42 characters per line (all characters incl. spaces and punctuation count 1 (guide does not specify; Netflix default)),
max 2 lines, reading speed 17 characters/second.
Rules: 1–12 spelled out, above 12 numerals; metric; space between number and unit/symbol: 6 km, 5 °C, 14 %; period as thousands separator for 5+ digits (50.300), decimal comma (1,5); straight double quotes without inner spaces; single quotes nested; no ellipsis or dash when a sentence continues into the next subtitle; 'Ok' spelling only; du is not capitalized; narrator addresses 'you' with du

For EACH cue answer with: OK, or ISSUE plus the problem and a better subtitle text.
Judge: meaning vs the Chinese, natural native wording, humor kept, readability, line breaks.
Do not rewrite cues that are fine. Answer ONLY with a JSON array, no prose:
[{"cue_id": "...", "verdict": "OK|ISSUE", "problem": "", "suggestion": ""}]

## Cues

### 009-01.2
- Chinese: 第二樣，是畢業學分不足的通知。沒錯，你已經延畢兩年了。
- English audio: Item two: a notice that you don't have enough credits to graduate. That's right. You're in year six of a four-year degree.
- Subtitle: 'Genau, du hättest schon\nvor zwei Jahren fertig sein sollen.'
- Translator note: 延畢兩年 → 'zwei Jahre über der Regelstudienzeit': das deutsche Konzept mit derselben Funktion (sollte längst fertig sein, hängt noch an der Uni). Rückgriff in 110-01 mit derselben Formulierung. 學分 → Leistungspunkte (ECTS).

### 039-01.1
- Chinese: 時間，回到六千六百五十萬年前的北美洲。
- English audio: Time rolls back to North America, 66.5 million years ago.
- Subtitle: 'Die Zeit läuft zurück:\nNordamerika vor 66,5 Millionen Jahren.'
- Translator note: Wortlaut 'Nordamerika vor 66,5 Millionen Jahren' wie 019-01.2. Dezimalkomma.

### 042-01.4
- Chinese: 這裡又熱又濕，因為那時候的地球比現在熱多了，連南北極都沒有大冰原呢。而第一個跑來歡迎你的，是蚊子。（停）都過了六千六百五十萬年，蚊子還是一模一樣。
- English audio: It's hot and humid here, because Earth in this era is way hotter than it is today. Even the North and South Poles don't have big ice sheets. And your welcoming committee? Mosquitoes. (pause) 66.5 million years, and mosquitoes haven't changed one bit.
- Subtitle: 'In 66,5 Millionen Jahren haben sich\nMücken kein bisschen verändert.'
- Translator note: Pointe nach dem mittleren （停） als eigener Cue. 都過了6650萬年 → 'In 66,5 Millionen Jahren' (von damals bis heute). Dezimalkomma.

### 055-01.1
- Chinese: 來，我們把鏡頭拉高一點。
- English audio: Okay, let's pull the camera up a little.
- Subtitle: 'Komm, wir gehen mit der Kamera höher.'
- Translator note: 鏡頭拉高 wörtlich als Kamerafahrt (Luftaufnahme im Bild).

### 058-01.3
- Chinese: 住在這裡的，也不是只有恐龍。河裡有鱷魚、烏龜和魚，草叢裡有蜥蜴和蛇，樹上有鳥，地上還有小小的哺乳動物，鑽來鑽去。（停）
- English audio: And it's not just dinosaurs living here. There are crocodiles, turtles, and fish in the river, lizards and snakes in the undergrowth, birds in the trees, and tiny mammals scurrying around on the ground. (pause)
- Subtitle: 'im Unterholz Eidechsen und Schlangen,\nin den Bäumen Vögel,'
- Translator note: 鑽來鑽去 → 'wuseln herum'. Das （停） am Zeilenende wird nicht geschrieben.

### 070-01.1
- Chinese: 蕨類擋得住牠的眼睛，卻擋不住牠的鼻子。因為暴龍的鼻子，比狗還要靈。
- English audio: The ferns can hide you from its eyes, but not from its nose. A T. rex's sense of smell is even better than a dog's.
- Subtitle: 'Die Farne verbergen dich vor seinen Augen,\naber nicht vor seiner Nase.'
- Translator note: Ab hier, wo der T. rex benannt ist, maskuline Pronomen ('seine', 'er'). 鼻子比狗還要靈 → 'riecht noch besser als ein Hund' (parallel zu 071 'sieht besser als ein Adler').

### 075-01.3
- Chinese: 至於那本生存指南，第一頁只寫了兩個字：快跑。可惜它現在躺在實驗室的桌上，旁邊，就是你的水壺。
- English audio: As for the survival guide, the first page says just two words: "Run away." Too bad it's sitting on a table back in the lab, right next to your water bottle.
- Subtitle: 'Leider liegt es gerade\nim Labor auf dem Tisch.'
- Translator note: 快跑 = zwei Schriftzeichen; 'Renn weg!' hält die Zahl 'zwei' korrekt (zwei Wörter). Trinkflasche wie 050. Satz geteilt, damit 'gleich daneben: deine Trinkflasche' als trockener Nachsatz kommt.

### 079-01.2
- Chinese: 等一下，先暫停。剛剛那兩招，為什麼一點用都沒有？
- English audio: Hold on. Time out. Why didn't either of those two tricks work at all?
- Subtitle: 'Warum haben die zwei Tricks von eben\nüberhaupt nichts gebracht?'
- Translator note: 那兩招 = Verstecken (Tipp eins) und Stillhalten (Tipp zwei); neutral 'Tricks', damit es zu jeder Benennung der Tipps in part_02 passt.

### 085-01.3
- Chinese: 他們把暴龍的頭骨，拿去做斷層掃描，看腦袋裡面留下來的形狀，就能推出牠的眼睛和鼻子，到底有多好。
- English audio: They run T. rex skulls through a CT scanner and look at the shape the brain left behind inside. From that, they can work out just how good its eyes and nose really are.
- Subtitle: 'Daraus leiten sie ab,\nwie gut seine Augen und seine Nase waren.'
- Translator note: 斷層掃描 → Computertomograf (CT); 'die Form, die das Gehirn hinterlassen hat' = Hirnschädelhöhle, wie im Original nicht fachsprachlich benannt.

### 086-01.2
- Chinese: 所以你剛剛那一招……（停）牠看得一清二楚，也聞得一清二楚。
- English audio: So that little move of yours... (pause) It saw you plain as day. And smelled you plain as day.
- Subtitle: 'Der T. rex hat dich glasklar gesehen.\nUnd glasklar gerochen.'
- Translator note: Das Original bricht mit '……（停）' ab; statt Auslassungspunkten (de-DE-Regel) als Frage formuliert. 一清二楚 steht im Original zweimal: die Wiederholung von 'glasklar' ist die Pointe (glasklar riechen) und daher gewollt.

### 090-01.1
- Chinese: 你一邊跑，一邊回頭舉起相機。手一直在抖，但你還是按下了快門。
- English audio: Still running, you turn and raise the camera. Your hands won't stop shaking, but you press the shutter anyway.
- Subtitle: 'Im Laufen drehst du dich um\nund hebst die Kamera.'

### 091-01.2
- Chinese: 照片有點糊，但看得出來是暴龍。（停）任務，總算完成一半啦。
- English audio: The photo's a little blurry, but it's clearly a T. rex. (pause) Mission: finally half done.
- Subtitle: 'Auftrag endlich zur Hälfte erledigt.'
- Translator note: 糊 → 'verwackelt' (passt zu den zitternden Händen in 090).

### 096-01.2
- Chinese: 所以動物越大，要站、要走、要跑，就需要越多的腿肌和腿骨。大到某個程度，跑步在物理上，就不可能了。
- English audio: So the bigger an animal gets, the more leg muscle and leg bone it needs just to stand, walk, and run. Past a certain size, running becomes physically impossible.
- Subtitle: 'braucht es zum Stehen, Gehen und Laufen.'

### 097-01.1
- Chinese: 暴龍腿上的肌肉，比例幾乎比歷史上任何動物都高。
- English audio: Proportionally, a T. rex has more leg muscle than almost any animal that's ever lived.
- Subtitle: 'Kaum ein Tier hatte je anteilig\nso viele Beinmuskeln wie der T. rex.'

### 099-01.2
- Chinese: 結果是：最小的跑不快，最大的也跑不快，跑最快的，是不大不小、剛剛好的。
- English audio: The result: the smallest animals aren't fast, the biggest aren't fast either, and the fastest ones are not too big, not too small, just the right size.
- Subtitle: 'Am schnellsten sind die\nmit genau der richtigen Größe.'
- Translator note: Rückgriff auf Lektion zwei (025): 'genau die richtige Größe' wortgleich.

### 100-01.2
- Chinese: 當然啦，身材也有關係。同樣的體重，人跟獵豹，跑起來就差得遠了。（停）
- English audio: Of course, body shape matters too. Same weight, but put a person and a cheetah side by side and it's not even close. (pause)
- Subtitle: 'Bei gleichem Gewicht liegen\nzwischen Mensch und Gepard Welten.'

### 101-01.1
- Chinese: 那科學家，又是怎麼算出暴龍有多快的呢？
- English audio: So how did scientists figure out how fast a T. rex was?
- Subtitle: 'Und wie haben Forscher berechnet,\nwie schnell der T. rex war?'

### 107-01.2
- Chinese: 但不管是哪一個答案，有一件事是確定的：暴龍加速慢，轉彎更慢。腳程不錯的人，很有機會邊跑邊轉彎，把牠甩在後面。
- English audio: But whichever answer is right, one thing's for sure: a T. rex is slow to speed up, and even slower to turn. If you're a decent runner, you've got a real shot at turning on the run and leaving it behind.
- Subtitle: 'Ein T. rex beschleunigt langsam\nund kommt noch langsamer um die Kurve.'
- Translator note: 邊跑邊轉彎 → 'einen Haken schlagen' (wie ein Hase; idiomatisch für das plötzliche Abbiegen auf der Flucht). Für 140–143 und 152–153 (急轉彎) empfohlen. 慢…更慢: Wiederholung 'langsam/langsamer' aus dem Original übernommen.

### 122-01.1
- Chinese: 你乾脆把電擊槍丟了出去，剛好打中牠的頭。（停）
- English audio: So you just throw the stun gun at it, and nail it right in the head. (pause)
- Subtitle: 'Kurzerhand wirfst du den Elektroschocker\nund triffst den Raptor genau am Kopf.'
- Translator note: Wichtig für 176 (Elektroschocker auf der Quittung).

### 123-01.1
- Chinese: 牠歪著頭看你，好像在問：就這樣喔？
- English audio: It tilts its head and looks at you, like it's asking, "That's it?"
- Subtitle: 'Er legt den Kopf schief,\nals wollte er fragen: "Das war\'s schon?"'

### 138-01.1
- Chinese: 結果發現，獵豹跑起來，比黑斑羚快很多；獅子，也比斑馬快一些。
- English audio: What they found: cheetahs are way faster than impalas, and lions are a little faster than zebras.
- Subtitle: 'Das Ergebnis:\nGeparden sind viel schneller als Impalas.'
- Translator note: 黑斑羚 → Impala (im Deutschen geläufig; Fachname Schwarzfersenantilope).

### 139-01.2
- Chinese: 牠們靠的，其實不是速度。黑斑羚明明可以跑得超級快，被追的時候，反而不跑到最快。
- English audio: And it's not speed that saves them. Impalas can run super fast, but when they're being chased, they actually don't go full speed.
- Subtitle: 'Dabei können Impalas superschnell rennen.'
- Translator note: 反而 → 'ausgerechnet'.

### 142-01.1
- Chinese: 第一招：牠還遠遠的時候，你就一直左彎右拐，但不要停、也不要變慢，先把距離拉開。
- English audio: Move one: while it's still far away, keep zigzagging left and right. But don't stop, and don't slow down. Put some distance between you first.
- Subtitle: 'Trick eins: Solange er noch weit weg ist,\nläufst du ständig im Zickzack.'
- Translator note: 第一招 → 'Trick eins' (analog zu 'Lektion eins'; 'Lektion' bleibt den Lektionen des Docs vorbehalten). 牠 = der Verfolger/T. rex → 'er'.

### 142-01.2
- Chinese: 第一招：牠還遠遠的時候，你就一直左彎右拐，但不要停、也不要變慢，先把距離拉開。
- English audio: Move one: while it's still far away, keep zigzagging left and right. But don't stop, and don't slow down. Put some distance between you first.
- Subtitle: 'Aber bleib nie stehen\nund werd bloß nicht langsamer.'
- Translator note: 第一招 → 'Trick eins' (analog zu 'Lektion eins'; 'Lektion' bleibt den Lektionen des Docs vorbehalten). 牠 = der Verfolger/T. rex → 'er'.

### 150-01.1
- Chinese: 你一落地，就繼續跑。
- English audio: You land, and you keep right on running.
- Subtitle: 'Kaum bist du unten, rennst du weiter.'
- Translator note: 一落地 = Landung nach dem Sprung (Bild).

### 150-02.2
- Chinese: 你聽得到牠在後面喘氣，（停）那個味道，聞起來像很久沒刷牙。
- English audio: You can hear it panting right behind you, (pause) and the smell? Like it hasn't brushed its teeth in ages.
- Subtitle: 'Und der Geruch?\nAls hätte es ewig nicht die Zähne geputzt.'
- Translator note: 'es' wie in der Cold-Open-Wiederholung ('das Ding'); ab 152 wird der T. rex wieder benannt. Mittleres （停） → eigener Cue.

### 153-01.1
- Chinese: 你再轉一次，牠又衝過頭了。時速五十三公里，根本轉不了彎嘛。
- English audio: You cut again, and it overshoots again. At about 33 miles an hour? No way it can make that turn.
- Subtitle: 'Noch ein Haken,\nund er rauscht schon wieder vorbei.'
- Translator note: 53 km/h wie im Chinesischen (und wie 133). 'um die Kurve' greift 151 auf.

### 160-01.1
- Chinese: 結果那顆石頭，眨了一下眼睛——甲龍被吵醒了。
- English audio: Then the rock blinks. The Ankylosaurus is awake.
- Subtitle: 'Dann blinzelt der Stein.'
- Translator note: Rückgriff auf 047: Anfang muss 047s Wortlaut aufgreifen; hier 'Dann blinzelt der Stein.' – mit part_02 (047-01) abgleichen. 被吵醒 → 'aufgewacht' (dass ihn der Aufprall geweckt hat, zeigt die Szene).

### 160-01.2
- Chinese: 結果那顆石頭，眨了一下眼睛——甲龍被吵醒了。
- English audio: Then the rock blinks. The Ankylosaurus is awake.
- Subtitle: 'Der Ankylosaurus ist aufgewacht.'
- Translator note: Rückgriff auf 047: Anfang muss 047s Wortlaut aufgreifen; hier 'Dann blinzelt der Stein.' – mit part_02 (047-01) abgleichen. 被吵醒 → 'aufgewacht' (dass ihn der Aufprall geweckt hat, zeigt die Szene).

### 161-01.1
- Chinese: 牠一尾錘揮過去，把青少年暴龍整隻打飛。
- English audio: It swings its tail club and sends the teenage T. rex flying.
- Subtitle: 'Ein Keulenhieb, und der junge T. rex\nfliegt in hohem Bogen davon.'
- Translator note: 尾錘 → Schwanzkeule (Fachbegriff für die Keule des Ankylosaurus). 青少年暴龍 → 'der junge T. rex' (mit part_03/133 abgleichen).

