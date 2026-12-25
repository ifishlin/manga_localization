You are a native Japanese (ja-JP) subtitle editor and fluent in Traditional Chinese. You are giving a
second opinion on subtitles written by someone else. Do not use any tools or files: everything you
need is below.

Context: a comic-style science-comedy video. The original narration is Chinese; the video is dubbed
in English; these subtitles are shown on the English-dubbed video. Subtitles may condense and
localize, but facts, numbers, plot and the timing of jokes must match the Chinese, and they must not
contradict the English audio.

Limits for ja-JP: max 13 characters per line (full-width char/space/punct = 1, half-width = 0.5 (horizontal)),
max 2 lines, reading speed 4 characters/second.
Rules: horizontal subtitles, max 13 full-width chars per line (vertical 11: not used); no 。 or 、: use a half-width space for 、 and a full-width space for 。; full-width ？ and ！, followed by a full-width space when a new sentence starts on the same line; single digits full-width (１), two or more digits half-width; no thousands commas; above 4 digits use kanji (１万2345); measurements in metric; dates 年月日; foreign names joined with half-width nakaguro (･); split sentence across events with two-em dash ―― (max two per sentence); ellipsis only for pauses/interruptions; narration and voice-over are italicized in Netflix delivery; SRT for YouTube has no italics: ignore

For EACH cue answer with: OK, or ISSUE plus the problem and a better subtitle text.
Judge: meaning vs the Chinese, natural native wording, humor kept, readability, line breaks.
Do not rewrite cues that are fine. Answer ONLY with a JSON array, no prose:
[{"cue_id": "...", "verdict": "OK|ISSUE", "problem": "", "suggestion": ""}]

## Cues

### 010-01.2
- Chinese: 第三樣呢，是一支手機，跟一把電擊槍。那把電擊槍，是上次打工的時候博士給你的。
- English audio: And item three: a phone, and a stun gun. The Doc gave you that stun gun the last time you did a job for him.
- Subtitle: 'スタンガンは前回のバイトで\n博士にもらった'
- Translator note: 博士はそのまま「博士」。打工→バイト。

### 011-01.1
- Chinese: 偏偏你只有一條充電線。（停）所以你當然是拿來充手機啦。
- English audio: Trouble is, you've only got one charging cable. (pause) So obviously, it went to the phone.
- Subtitle: 'なのに充電ケーブルは\n１本だけ'
- Translator note: 行中の（停）の前後で字幕を分割（011-01.1 前振り／011-01.2 オチ）。120–121・182 の回収のため「充電ケーブル」「充電」を使用。

### 011-01.2
- Chinese: 偏偏你只有一條充電線。（停）所以你當然是拿來充手機啦。
- English audio: Trouble is, you've only got one charging cable. (pause) So obviously, it went to the phone.
- Subtitle: 'だから当然\nスマホを充電した'
- Translator note: 行中の（停）の前後で字幕を分割（011-01.1 前振り／011-01.2 オチ）。120–121・182 の回収のため「充電ケーブル」「充電」を使用。

### 012-01.2
- Chinese: 就在這時候，手機亮了。是博士傳來的訊息：又有工作囉，時薪很不錯，記得帶電擊槍。
- English audio: Just then, your phone lights up. It's a text from the Doc: "Got another job for you! Great hourly pay. Don't forget the stun gun."
- Subtitle: '「また仕事あるぞ 高時給だ\nスタンガン忘れずに」'
- Translator note: メッセージ本文は「」で引用。

### 023-01.1
- Chinese: 接著，博士開始上課。第一課：越大隻的，跑得越慢。他一手拿著大恐龍，一手拿著小恐龍，大的這隻，身高是小的兩倍。可是牠的腿能撐住的力氣只多四倍，體重卻足足重了八倍。腿撐不住，當然就跑不快啦。
- English audio: Then the Doc starts class. Lesson one: The bigger the animal, the slower it runs. He's holding a big dinosaur in one hand and a little one in the other. The big one is twice as tall as the little one. But its legs can only handle four times the force, while it weighs a whole eight times as much. If its legs can't hold it up, then of course it can't run fast.
- Subtitle: '博士の講義が始まる\nその１ 大きいほど足が遅い'
- Translator note: Lesson one/two/three→「講義その１／その２／その３」で統一（099・115・151 の回収も同じ形）。２倍・４倍・８倍は原文どおり。

### 037-01.1
- Chinese: 博士說，等你準備好，他再拉下拉桿。（停）結果他直接就拉了。
- English audio: The Doc says he'll pull the lever once you're ready. (pause) Then he pulls it anyway.
- Subtitle: '博士いわく\n準備できたらレバーを引く'
- Translator note: （停）の後のオチは別キュー。

### 037-01.2
- Chinese: 博士說，等你準備好，他再拉下拉桿。（停）結果他直接就拉了。
- English audio: The Doc says he'll pull the lever once you're ready. (pause) Then he pulls it anyway.
- Subtitle: 'と思ったら すぐ引いた'
- Translator note: （停）の後のオチは別キュー。

### 039-02.1
- Chinese: 那時候的北美洲，中間原本有一大片海，而你，就掉在西邊這一半。
- English audio: Back then, North America had a huge sea running down the middle. And you land in the western half.
- Subtitle: '当時の北米は もともと\n真ん中が大きな海だった'
- Translator note: 056-02 の「原本有一大片海」と同じ海。両方とも「大きな海」。

### 042-01.1
- Chinese: 這裡又熱又濕，因為那時候的地球比現在熱多了，連南北極都沒有大冰原呢。而第一個跑來歡迎你的，是蚊子。（停）都過了六千六百五十萬年，蚊子還是一模一樣。
- English audio: It's hot and humid here, because Earth in this era is way hotter than it is today. Even the North and South Poles don't have big ice sheets. And your welcoming committee? Mosquitoes. (pause) 66.5 million years, and mosquitoes haven't changed one bit.
- Subtitle: 'ここは蒸し暑い\n今より地球がずっと暑いから'
- Translator note: 南北極→日本語の慣用順「北極にも南極にも」。（停）の後のオチ（蚊は変わらない）は別キュー。

### 055-01.1
- Chinese: 來，我們把鏡頭拉高一點。
- English audio: Okay, let's pull the camera up a little.
- Subtitle: 'さあ 上から見てみよう'
- Translator note: 鏡頭拉高→カメラを上げる（実際に空撮へ切り替わる）。

### 064-01.1
- Chinese: 這時對岸的鴨嘴龍，同時抬起頭，全都不喝水了。而牠們，全都在看你的後面。
- English audio: Just then, the Edmontosaurus across the river all lift their heads at once and stop drinking. And every one of them is looking behind you.
- Subtitle: '対岸のエドモントサウルスが\n一斉に顔を上げる'
- Translator note: 鴨嘴龍→エドモントサウルス（052 と同じ）。

### 064-01.2
- Chinese: 這時對岸的鴨嘴龍，同時抬起頭，全都不喝水了。而牠們，全都在看你的後面。
- English audio: Just then, the Edmontosaurus across the river all lift their heads at once and stop drinking. And every one of them is looking behind you.
- Subtitle: '水を飲むのをやめ\nみんな 君の背後を見ている'
- Translator note: 鴨嘴龍→エドモントサウルス（052 と同じ）。

### 066-01.1
- Chinese: 樹的後面，慢慢探出一顆頭。牠沒有吼叫，牠在聞。
- English audio: Slowly, a head pokes out from behind a tree. It isn't roaring. It's sniffing.
- Subtitle: '木の陰から\nゆっくり頭がのぞく'
- Translator note: 070（鼻）・083 の前振り。

### 067-01.3
- Chinese: 牠跟長頸鹿一樣高，跟大象一樣重，大概八公噸。一口咬下去，連三角龍的骨頭都咬得穿。而你，只到牠的膝蓋而已。
- English audio: It's as tall as a giraffe and as heavy as an elephant: about nine tons. One bite can crunch right through a Triceratops bone. And you? You barely come up to its knee.
- Subtitle: 'そして君は\nヤツのひざまでしかない'
- Translator note: 八公噸→８トン（原文どおり。088 の「七噸」とは別の値だが原文の不一致として照合のみ）。ゾウとの比較と８トンの両方を残す。

### 077-01.1
- Chinese: 牠這一口，咬了個空。不是你反應快，是運氣好。每天只敲鍵盤的那雙手，早就沒力了。
- English audio: Its jaws snap shut on thin air. Not because you're quick. Because you got lucky. Those hands of yours, which do nothing but type all day, have already given out.
- Subtitle: 'ヤツのひと噛みは空振り'
- Translator note: 手が限界で枝から落ちたので噛みつきが外れた（画像で確認）。「敲鍵盤」は「打つ」とし、博士の「叩く」（038・168・169）と語がぶつからないようにした。

### 079-01.1
- Chinese: 等一下，先暫停。剛剛那兩招，為什麼一點用都沒有？
- English audio: Hold on. Time out. Why didn't either of those two tricks work at all?
- Subtitle: 'ここでいったんストップ'
- Translator note: 「那兩招」＝068 の記事の秘訣一（隠れる）と秘訣二（動かない）。part_02 の「秘訣その１／その２」系の訳語に合わせて「秘訣」とした（part_02 が別の語を使っていれば統合時にそろえること）。

### 080-01.1
- Chinese: 先說『你不動，暴龍就看不到你』。這句話是從電影《侏羅紀公園》來的，科學上，根本沒有任何根據。
- English audio: Let's start with "If you don't move, the T. rex can't see you." That idea comes from the movie Jurassic Park. Scientifically, there's no basis for it at all.
- Subtitle: 'まず「じっとしてれば\nヤツには見えない」説'
- Translator note: 原文はここで映画名を明示するので邦題『ジュラシック･パーク』を使用（中黒は外国語名の規則に合わせ半角）。字幕では引用中の主語を「ヤツ」（003 でティラノサウルスを指した語）にして短縮。

### 098-01.2
- Chinese: 那暴龍到底能跑多快？二〇一七年，德國的科學家希爾特，只用動物的體重，就算出了牠們能跑多快。
- English audio: So how fast can a T. rex really run? In 2017, a German scientist named Hirt figured out how fast animals can run using nothing but their body weight.
- Subtitle: '2017年 ドイツの\n科学者ヒルトは――'
- Translator note: Hirt→ヒルト。2017年は原文どおり。

### 101-02.1
- Chinese: 一九七〇年代，英國的動物學家亞歷山大，發現了一件事：不管是雪貂還是犀牛，動物跑起來，都遵守同一套規律，跟腿有多長、一步跨多遠有關。
- English audio: Back in the 1970s, a British zoologist named Alexander noticed something: from a ferret to a rhino, every animal follows the same basic rule when it runs, and it all comes down to how long its legs are and how far each stride goes.
- Subtitle: '1970年代 英国の動物学者\nアレクサンダーが――'
- Translator note: Alexander→アレクサンダー（R. McNeill Alexander の日本語表記として一般的）。雪貂→フェレット、犀牛→サイ。

### 104-01.1
- Chinese: 到了二〇二〇年，又有一組科學家，把好幾套算法湊在一起，加上新挖到的化石，一口氣估算了七十幾種恐龍。結果發現，有些恐龍的長腿，是為了走遠路也不會累。
- English audio: Then in 2020, another team of scientists combined several of these methods, threw in newly dug-up fossils, and estimated speeds for more than 70 kinds of dinosaurs all at once. It turned out some dinosaurs had long legs so they could walk long distances without getting tired.
- Subtitle: '2020年には\n別の研究チームが――'
- Translator note: 「七十幾種」→「70種あまり」。2020年は原文どおり。

### 105-01.1
- Chinese: 另外，二〇一七年也有科學家用電腦，把暴龍的骨頭和肌肉，整個模擬出來。結果是：牠只能快走，真的跑起來，腿骨會撐不住。
- English audio: Also in 2017, other scientists used a computer to build a full simulation of a T. rex's bones and muscles. The result: it could only power walk. If it actually tried to run, its leg bones would give out.
- Subtitle: 'また2017年 別の科学者が\nコンピューターで――'
- Translator note: 快走→「早歩き」（089・097-02 と統一）。098 のヒルトとは別の研究（原文「也有科學家」）。

### 107-01.4
- Chinese: 但不管是哪一個答案，有一件事是確定的：暴龍加速慢，轉彎更慢。腳程不錯的人，很有機會邊跑邊轉彎，把牠甩在後面。
- English audio: But whichever answer is right, one thing's for sure: a T. rex is slow to speed up, and even slower to turn. If you're a decent runner, you've got a real shot at turning on the run and leaving it behind.
- Subtitle: '足に自信がある人なら\n走りながら曲がって――'
- Translator note: 「轉彎」→「曲がる」。151（講義その３「跑得越快，就越難轉彎」）と 141–143、152–153 の方向転換の話の前振り。

### 109-01.3
- Chinese: 逃過一劫的你，沿著河往下游走，還吹起了口哨。照片已經到手，現在只差一顆牙齒了。暴龍那麼多，總會有一隻掉牙吧。
- English audio: Fresh off your narrow escape, you head downstream along the river, whistling. You've got the photo. Now all you need is a tooth. With this many T. rexes around, one of them's bound to lose a tooth sooner or later.
- Subtitle: 'ティラノサウルスだらけだ\n１頭くらい歯が抜けるさ'

### 110-01.3
- Chinese: 而且你還跑贏了暴龍耶，你是史上第一個跑贏暴龍的大學生。（停）也是史上第一個，延畢兩年的。
- English audio: And hey, you outran a T. rex! You're the first college student in history to outrun a T. rex. (pause) Also the first one ever in year six of a four-year degree.
- Subtitle: 'そして史上初の\n２年留年した大学生でもある'
- Translator note: 延畢兩年→「２年留年」（009-01 の回収、part_01 の指定どおり）。前半は得意げ、（停）の後のオチは別キュー。

### 118-01.1
- Chinese: 牠時速大概二十四到三十二公里，跟你跑得差不多快。
- English audio: It can run about 15 to 20 miles an hour. That's about as fast as you.
- Subtitle: '時速約24～32キロ\n君と同じくらいの速さ'
- Translator note: 時速24〜32キロは原文どおり（027 の普通の人の時速24キロと対応）。

### 137-01.2
- Chinese: 有一位研究動物怎麼跑的科學家，叫做威爾森。他在獵豹、獅子，還有牠們的獵物身上，裝上感應器，量出牠們到底跑多快、又怎麼轉彎。
- English audio: There's a scientist named Wilson who studies how animals run. He put sensors on cheetahs, lions, and the animals they hunt, to measure exactly how fast they go and how they turn.
- Subtitle: 'チーターやライオンと\n獲物にセンサーをつけ――'
- Translator note: 威爾森→ウィルソン。

### 143-01.1
- Chinese: 第二招：等牠快追到你，只剩兩、三步的時候，猛地煞車，來一個急轉彎，再衝出去。
- English audio: Move two: when it's almost on you, just two or three steps behind, slam on the brakes, cut hard, and take off again.
- Subtitle: '作戦その２\nあと２～３歩に迫ったら――'
- Translator note: 第二招→作戦その２。

### 156-01.2
- Chinese: 其實人類本來就很會跑長跑，你只要撐久一點就好。（停）問題是，你連體育學分都還沒修完。
- English audio: See, humans are born distance runners. You just have to hold out a little longer. (pause) Problem is, you haven't even finished your PE credits.
- Subtitle: '問題は 君がまだ\n体育の単位も取ってないこと'
- Translator note: 體育學分→体育の単位（日本の大学にも体育・スポーツ実技の必修単位があり、機能は同じ）。（停）の前後で字幕を分割。

### 172-01.1
- Chinese: 你終於回來了，全身是泥巴，躺在實驗室的地上。
- English audio: You're finally back, covered in mud, lying on the lab floor.
- Subtitle: '泥だらけで やっと帰還\n研究室の床に転がる'

### 178-01.1
- Chinese: 接著，他又拿出下一張任務單。
- English audio: Then he pulls out your next assignment.
- Subtitle: 'さらに博士は\n次の依頼書を出す'
- Translator note: 任務單→依頼書（バイトの依頼）。

