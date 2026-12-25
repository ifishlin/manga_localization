You are a native American English voice-over script editor, fluent in Traditional Chinese. You are
giving a second opinion on lines written by someone else. Do not use any tools or files: everything
you need is below.

Context: a finished comic-style science-comedy video in Chinese is being released in English. The
pictures stay; the Chinese narration is replaced by this English script, read by TTS (ElevenLabs).
Faithful localization, not adaptation: same facts, numbers, plot, jokes and joke position; one English
line per Chinese line. (pause) marks a timed pause. Units: imperial, key science numbers may add metric.

For EACH line answer: OK, or ISSUE plus the problem and a better English line.
Judge: meaning vs the Chinese, natural spoken American English, easy for TTS to read, humor and timing kept.
Do not rewrite lines that are fine. Answer ONLY with a JSON array, no prose:
[{"cue_id": "<line id>", "verdict": "OK|ISSUE", "problem": "", "suggestion": ""}]

## Lines

### 008-01
- Chinese: 第一樣，是帳單。電費、房租、學貸，而且每一張都蓋著紅紅的逾期章。
- English: Item one: bills. Electric, rent, student loans. And every single one has a bright red past-due stamp on it.
- Translator note: Lowercase on purpose: all-caps may be spelled out letter by letter by TTS.

### 009-01
- Chinese: 第二樣，是畢業學分不足的通知。沒錯，你已經延畢兩年了。
- English: Item two: a notice that you don't have enough credits to graduate. That's right. You're in year six of a four-year degree.
- Translator note: Callback at 110-01 (史上第一個延畢兩年的) must use the same idea, e.g. 'the first one in year six of a four-year degree'.

### 009-02
- Chinese: （停）而現在最關心你的人，是系辦的助理。
- English: (pause) And these days, the person who cares about you most is your department's admin assistant.
- Translator note: Glossary: 系辦的助理 = department admin assistant (was pending).

### 011-01
- Chinese: 偏偏你只有一條充電線。（停）所以你當然是拿來充手機啦。
- English: Trouble is, you've only got one charging cable. (pause) So obviously, it went to the phone.
- Translator note: Setup for 120-01/121-01 (stun gun is dead, phone is at 100%) and 182-01.

### 027-01
- Chinese: 博士拿出碼表，叫你跑一趟給他看。一般人跑步時速大概二十四公里，奧運選手可以到四十四公里。（停）
- English: The Doc pulls out a stopwatch and tells you to run for him. The average person runs about 15 miles an hour. An Olympian can hit about 27. (pause)

### 037-01
- Chinese: 博士說，等你準備好，他再拉下拉桿。（停）結果他直接就拉了。
- English: The Doc says he'll pull the lever once you're ready. (pause) Then he pulls it anyway.

### 042-01
- Chinese: 這裡又熱又濕，因為那時候的地球比現在熱多了，連南北極都沒有大冰原呢。而第一個跑來歡迎你的，是蚊子。（停）都過了六千六百五十萬年，蚊子還是一模一樣。
- English: It's hot and humid here, because Earth in this era is way hotter than it is today. Even the North and South Poles don't have big ice sheets. And your welcoming committee? Mosquitoes. (pause) 66.5 million years, and mosquitoes haven't changed one bit.

### 061-01
- Chinese: 所以啊，你現在站的這個地方……（停）就是暴龍的老家。
- English: So the spot you're standing on right now... (pause) is T. rex's hometown.

### 086-01
- Chinese: 所以你剛剛那一招……（停）牠看得一清二楚，也聞得一清二楚。
- English: So that little move of yours... (pause) It saw you plain as day. And smelled you plain as day.

### 089-01
- Chinese: 牠最快，大概只有時速十九公里。（停）這個速度啊，叫做快走。
- English: Its top speed is only about 12 miles an hour, or 19 kilometers an hour. (pause) There's a name for that: power walking.
- Translator note: TERM: 快走 recurs in 097-02 and 105-01 (other batches). Suggest 'power walk' in jokes, 'a fast walk' in the science lines.

### 091-01
- Chinese: 照片有點糊，但看得出來是暴龍。（停）任務，總算完成一半啦。
- English: The photo's a little blurry, but it's clearly a T. rex. (pause) Mission: finally half done.

### 097-02
- Chinese: 可是再壯也沒用，只要力氣超過快走，牠的腿骨就會碎掉。（停）
- English: But all that muscle doesn't help. If it pushes any harder than a power walk, its leg bones break. (pause)
- Translator note: Keep 'fast walk' consistent with 089 and 105.

### 099-02
- Chinese: 只要超過大約兩千七百公斤的恐龍，年輕、體能好的人，大概都跑得掉。
- English: So any dinosaur over about 6,000 pounds? A young, fit person could probably outrun it.
- Translator note: If the editor wants the metric repeat here too: 'about 6,000 pounds, or 2,700 kilograms'.

### 100-01
- Chinese: 當然啦，身材也有關係。同樣的體重，人跟獵豹，跑起來就差得遠了。（停）
- English: Of course, body shape matters too. Same weight, but put a person and a cheetah side by side and it's not even close. (pause)

### 106-01
- Chinese: 不過，這件事到現在，其實還在吵。也有人算出，暴龍說不定能跑到時速三十幾公里，跟腳踏車差不多。
- English: Then again, people are still arguing about this. Some have calculated that a T. rex might hit over 20 miles an hour, about as fast as a bike.

### 110-01
- Chinese: 而且你還跑贏了暴龍耶，你是史上第一個跑贏暴龍的大學生。（停）也是史上第一個，延畢兩年的。
- English: And hey, you outran a T. rex! You're the first college student in history to outrun a T. rex. (pause) Also the first one ever in year six of a four-year degree.
- Translator note: The literal claim (first ever) is deliberate exaggeration in the source; kept.

### 111-01
- Chinese: 你蹲在河邊，總算喝到水了。（停）喝完一抬頭，你發現這裡什麼遮蔽都沒有，你就像自助餐檯上的最後一塊雞排。（停）於是你走進樹林。嗯，至少樹林裡，看起來比較不像餐廳。
- English: You crouch by the river and finally get a drink. (pause) When you look up, you realize there's no cover out here at all. You're like the last piece of fried chicken on the buffet table. (pause) So you head into the woods. Well, at least the woods look a little less like a restaurant.

### 112-01
- Chinese: 你開心地自拍了一張。（停）
- English: Feeling pretty great, you snap a selfie. (pause)

### 116-01
- Chinese: 就在這時，你背後的蕨類，動了一下。（停）
- English: Just then, the ferns behind you rustle. (pause)

### 122-01
- Chinese: 你乾脆把電擊槍丟了出去，剛好打中牠的頭。（停）
- English: So you just throw the stun gun at it, and nail it right in the head. (pause)

### 125-01
- Chinese: 第二隻，是腫頭龍。牠的頭頂上，有一塊又圓又厚的骨頭，（停）活像是戴了一頂安全帽出門。
- English: Second up: a Pachycephalosaurus. On top of its head, there's a round, thick dome of bone, (pause) like it left the house wearing a helmet.

### 126-01
- Chinese: 牠低著頭，直直朝你衝過來，你往旁邊一閃。（停）
- English: It lowers its head and charges straight at you. You dodge to the side. (pause)

### 129-01
- Chinese: 牠衝到你身邊，一口叼走了你的帽子。（停）看起來，牠好像只想要那頂帽子。
- English: It dashes up beside you and snatches your hat right off your head. (pause) Apparently, the hat is all it wanted.
- Translator note: 'your hat' per style sheet. 'with its beak' could be added but felt redundant.

### 136-01
- Chinese: 這時候，你應該翻開生存指南。（停）可惜啊，它又留在實驗室了。
- English: This is where you'd open the survival guide. (pause) Too bad it's back at the lab. Again.

### 150-02
- Chinese: 你聽得到牠在後面喘氣，（停）那個味道，聞起來像很久沒刷牙。
- English: You can hear it panting right behind you, (pause) and the smell? Like it hasn't brushed its teeth in ages.

### 153-01
- Chinese: 你再轉一次，牠又衝過頭了。時速五十三公里，根本轉不了彎嘛。
- English: You cut again, and it overshoots again. At about 33 miles an hour? No way it can make that turn.
- Translator note: Same figure as 133 (about 33 miles an hour).

### 156-01
- Chinese: 其實人類本來就很會跑長跑，你只要撐久一點就好。（停）問題是，你連體育學分都還沒修完。
- English: See, humans are born distance runners. You just have to hold out a little longer. (pause) Problem is, you haven't even finished your PE credits.
- Translator note: US colleges rarely require PE credits, but 'PE credits' is understood and locked by the style sheet.

### 160-01
- Chinese: 結果那顆石頭，眨了一下眼睛——甲龍被吵醒了。
- English: Then the rock blinks. The Ankylosaurus is awake.
- Translator note: Reconcile with 047's final wording. If 047 changes, change this to match.

### 162-01
- Chinese: 你早就不記得那顆石頭了，（停）但是石頭，還記得你喔。
- English: You'd forgotten all about that rock, (pause) but the rock sure remembers you.
- Translator note: Callback to 046-048 (the rock you sat on).

### 176-01
- Chinese: 收據上畫著：一台壞掉的相機，還有一把電擊槍。（停）
- English: The receipt has drawings on it: a broken camera, and a stun gun. (pause)
- Translator note: Pays off 122 (you threw the stun gun away).

