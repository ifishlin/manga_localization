# EP1 德文配音稿 Codex 定稿審查（2026-12-23，gpt-6.3-astra）

請求：EP1_de/prompt.txt（整份 script.csv + 中文 + TTS 政策），回覆如下。採用與否見 codex_changes_20261223.csv；拒絕的在 apply_de.py 的 REJECT。

EP1R-02-N03 | LOSS | 把關心你的系辦助理變成整個 Prüfungsamt，少了那個具體人物的笑點。 | Zweitens, ein Brief. Dir fehlen noch Leistungspunkte. Zwei Jahre Verspätung. (pause) Wer sorgt sich am meisten um dich? Die Assistenzkraft im Prüfungsamt.  
EP1R-04-N07 | LOSS | das mit der richtigen Größe 沒有明確點出中等體型，削弱後面青少年暴龍的伏筆。 | Lektion zwei. Am schnellsten sind weder die größten noch die kleinsten Tiere, sondern die mittelgroßen, so um die neunzig Kilo. Ab zweitausendsiebenhundert Kilo bremst das eigene Gewicht.  
EP1R-04-N10 | UNNATURAL | die Stoppuhr drücken 搭配生硬，而且 Blick aufs Handy 漏了邊走邊滑手機。 | Du schlenderst ins Ziel und scrollst dabei. Der Doc startet die Stoppuhr gar nicht erst.  
EP1R-04-N11 | WRONG | 三次追捕逃掉兩次，被改成三隻羚羊逃掉兩隻。 | Lektion drei. Je schneller, desto schwerer die Kurve. Bei zwei von drei Jagden entkommt die Antilope dem Geparden.  
EP1R-04-N14 | LOSS | voller Klebeband 沒有表現膠帶纏得亂七八糟的喜感，也漏了推過來的動作。 | Vor dem Start schiebt dir der Doc drei Sachen zu. Kamera, Probenbeutel und Knopf. Der ist wild mit Klebeband umwickelt.  
EP1R-04-18f | LOSS | 前格唯一提到的物件是拉桿，這裡只說 drauf 容易讓人以為博士拍的是拉桿。 | Die Maschine reagiert nicht. Der Doc haut kräftig drauf.  
EP1R-06-02 | WRONG | keine Polkappen 比中文的沒有大型冰原更絕對。 | Heiß und schwül. Die Erde war viel wärmer. Nicht mal an den Polen gab es große Eisschilde. Und wer begrüßt dich zuerst? Die Mücken. (pause) Sechsundsechzig Millionen Jahre, und die Mücken sind noch genau dieselben.  
EP1R-08-08 | WRONG | Gebüsch 是灌木叢，中文是草叢。 | Hier leben nicht nur Dinos. Im Fluss Krokodile, Schildkröten, Fische. Im hohen Gras Eidechsen und Schlangen, in den Bäumen Vögel. Am Boden wuseln kleine Säugetiere. (pause)  
EP1R-08-11d | WRONG | die ersten Knochen 指最早發現的幾塊骨頭，與第一具骨骸不同。 | Neunzehnhundertzwei grub man hier das erste Skelett eines T. rex aus.  
EP1R-09-01 | LOSS | läuft noch Wasser nach 沒有呈現水慢慢從泥巴滲出的新鮮腳印線索。 | Du schaust runter. Neben deinem Schuh ein Fußabdruck, so lang wie dein Bein. Drei Zehen. Am Rand sickert noch Wasser aus dem Schlamm.  
EP1R-09-06d | TTS | Triceratops-Knochen 容易觸發英語讀音及連字號處的異常斷句，建議用德語讀音拼法拆開。 | So hoch wie eine Giraffe, so schwer wie ein Elefant, etwa acht Tonnen. Er beißt sogar die Knochen eines Trizeratops durch. Und du reichst ihm gerade bis zum Knie.  
EP1R-09-07d | UNNATURAL | einen T. rex überleben 也可以理解成活得比暴龍久，求生文章通常會明說遇上暴龍。 | Da war doch der Artikel auf dem Handy! Drei Tipps, wie du eine Begegnung mit einem T. rex überlebst. Sogar offline! Wie schlau von dir.  
EP1R-09-09 | WRONG | Ein T. rex riecht extrem gut 也很容易聽成暴龍聞起來很香。 | Die Farne täuschen seine Augen, aber nicht seine Nase. Ein T. rex kann extrem gut riechen.  
EP1R-10-02 | TTS | Erstens 後仍有冒號，容易把電影迷思念成新一輪求生指令，後面也沒有 Zweitens。 | Erst mal die Sache mit dem Stillhalten. Angeblich sieht er dich dann nicht. Das stammt aus Jurassic Park. Wissenschaftlich ist da gar nichts dran.  
EP1R-10-03 | UNNATURAL | 兩眼各有一個視野互相重疊，不能用單數 Blickfeld 自己跟自己重疊。 | Die Augen zeigen nach vorn. Ihre Blickfelder überlappen sich um rund fünfundfünfzig Grad, mehr als beim Adler.  
EP1R-11-02 | UNNATURAL | So viel Gewicht kann nicht rennen 把重量當成跑步的主體，德語聽起來很生硬。 | Doch dann wird er langsamer. Er ist zu schwer zum Rennen. Dabei würden ihm die Beinknochen brechen.  
c7ef3d7 | WRONG | nur so stark, wie er dick ist 容易讓人理解成承重能力與粗細成正比，跟下一句四倍的說明衝突。 | Doppelt so dicke Knochen halten nur viermal so viel aus. Im Verhältnis ist jeder Knochen also doppelt so stark belastet.  
EP1R-12-09d | WRONG | mehr Muskeln und Knochen 聽起來像需要更多根骨頭，也漏掉了腿部的限定。 | Größere Tiere brauchen zum Stehen, Gehen und Rennen stärkere Muskeln und Knochen in den Beinen. Irgendwann ist Rennen physikalisch unmöglich.  
EP1R-12-11d | UNNATURAL | so viel Beinmuskeln 的數量搭配不對，這裡要表達的是腿部肌肉量。 | Kaum ein Tier hatte je anteilig so viel Beinmuskulatur wie der T. rex. Nützt nichts. Wird er schneller als beim Powerwalking, brechen ihm die Beinknochen. (pause)  
EP1R-12-15d | LOSS | 漏了研究對象是各種動物，接在暴龍問題後面會聽成希爾特只計算了暴龍。 | Wie schnell ist ein T. rex? Zweitausendsiebzehn berechnete die deutsche Forscherin Hirt das Tempo von Tieren nur aus ihrem Gewicht.  
EP1R-12-16 | UNNATURAL | Am schnellsten ist die Mitte 把抽象的中間當成會跑的主體，德語不自然。 | Die kleinsten Tiere sind langsam, die größten auch. Am schnellsten sind die mittelgroßen. Dinos ab etwa zweitausendsiebenhundert Kilo kann ein fitter junger Mensch wohl abhängen.  
ce76e78 | UNNATURAL | Es hängt an Beinlänge und Schrittlänge 在說明科學上的依存關係時搭配不自然，主詞也不明確。 | Ob Frettchen oder Nashorn, für alle gilt beim Laufen dieselbe Regel. Das Tempo hängt von der Beinlänge und der Schrittlänge ab.  
EP1R-12-19 | UNNATURAL | wie weit ein Schritt geht 不符合德語描述步幅的習慣，und du hast das Tempo 也說得過於確定。 | Miss, wie hoch der Hintern des Dinos ist und wie lang seine Schritte sind. So schätzt du sein Tempo. Beim Pendel verrät die Länge, wie schnell es schwingt. Beim Dino kann man aber weit danebenliegen.  
EP1R-12-21 | UNNATURAL | kombinierte mehrere Methoden plus neue Fossilien 搭配生硬，後面的 Manche langen Beine 也缺少自然的動物主體。 | Zweitausendzwanzig kombinierte ein Team mehrere Methoden, bezog neue Fossilfunde ein und schätzte das Tempo von über siebzig Dinoarten. Manchen halfen lange Beine, weite Strecken zu gehen, ohne müde zu werden.  
EP1R-12-26d | UNNATURAL | mit Haken abhängen 不符合德語描述跑步急轉彎的慣用搭配。 | Eins ist sicher. Ein T. rex kommt langsam in Fahrt und noch langsamer um die Kurve. Wer gut läuft und Haken schlägt, hat gute Chancen, ihn abzuhängen.  
EP1R-13-05f | LOSS | 漏了突然想起博士教過的內容，讓上一格笑容僵住的原因不夠明確。 | Da fällt dir ein, was der Doc sagte, als du gegähnt hast. Am schnellsten sind nicht die größten Dinos, sondern die mittelgroßen.  
EP1R-14-09 | TTS | Pachycephalosaurus 的 cephalo 容易被英語聲線念成英語的 s 音，建議把 c 改成德語 z 引導發音。 | Nummer zwei, ein Pachyzephalosaurus. Auf dem Kopf eine dicke runde Knochenplatte, (pause) als trüge er einen Helm.  
EP1R-14-12d | TTS | Struthiomimus 的 th 容易被英語聲線念成咬舌音，德語這裡應念 t。 | Nummer drei, ein Strutiomimus. Wie ein Strauß ohne Flügel, dünne lange Beine.  
EP1R-14-16 | LOSS | Sie jagen nicht. Sie fliehen. 漏了原來剛才根本沒有在追你的反轉，也弱化了逃命的急迫感。 | Nicht wegen dir. Insekten und Vögel verstummen. Keiner der drei schaut zurück. (pause) Da begreifst du es. Sie haben dich gar nicht gejagt. Sie sind um ihr Leben gerannt.  
EP1R-14-17d | TTS | Triceratops 容易被切換成英語讀音，建議與 09-06d 統一使用德語讀音拼法。 | Im Schatten zwei leuchtende gelbe Augen. Ein junger T. rex, vierzehn Jahre alt. Noch schlank, etwa neunhundert Kilo, schafft aber Tempo dreiundfünfzig. Ausgewachsene T. rex fressen Trizeratops. Die Jungen mögen am liebsten Beute in deiner Größe.  
EP1R-15-03 | UNNATURAL | Kurven messen 聽起來像測量曲線本身，沒有清楚表達研究動物如何轉彎。 | Wilson erforscht, wie Tiere rennen. Er hat Geparden, Löwen und ihrer Beute Sensoren verpasst und gemessen, wie schnell sie laufen und wie sie die Richtung wechseln.  
EP1R-15-10n | LOSS | weiter 漏掉急轉後重新衝刺的動作，einen Bogen 也沒表達追捕者必須繞大圈。 | Trick zwei. Ist er nur noch zwei, drei Schritte hinter dir, brems scharf, schlag einen Haken und sprinte los. Er ist zu schnell zum Bremsen und muss einen weiten Bogen laufen. Das bringt dir ein, zwei Schritte.  
EP1R-16-P01 | LOSS | 漏了兩旁的樹，這格預算足以完整重現開場旁白。 | Du rennst. Unter dir nur Schlamm. Und die Bäume links und rechts sind drei Stockwerke hoch.  
EP1R-16-04 | UNNATURAL | als hätte es ewig nicht Zähne geputzt 語序生硬，連續兩個 es 也讓氣味和暴龍的指涉混在一起。 | Du landest und rennst weiter. Du hörst ihn hinter dir keuchen. (pause) Sein Atem riecht, als hätte er sich ewig nicht die Zähne geputzt.  
EP1R-16-07d | UNNATURAL | geht keine Kurve 不是德語描述轉不過彎的自然說法。 | Noch ein Haken, wieder vorbei. Bei Tempo dreiundfünfzig kriegt er die Kurve nicht.  
EP1R-16-10d | LOSS | Punkte in Sport 容易聽成體育成績，弱化了大學生連體育學分都沒修完的笑點。 | Menschen sind gute Langstreckenläufer. Halt noch etwas durch. (pause) Blöd nur, dass dir sogar noch die Leistungspunkte für Sport fehlen.  
EP1R-18-N03 | LOSS | keine Kamera mehr 說得太直接，少了中文故意輕描淡寫的不太算是相機。 | Das Foto ist noch da. (pause) Aber ob man das Ding noch Kamera nennen kann?  
EP1R-18-N07 | UNNATURAL | zückt 需要搭配具體拿出來的物件，Auftrag 是抽象的任務。 | Dann zückt er den nächsten Auftragszettel.  
EP1R-18-N09 | LOSS | 漏了博士信誓旦旦的「一定」，讓後面重複上次承諾的笑點變弱。 | Nächstes Mal zahlt er ganz bestimmt, sagt der Doc. (pause) Hat er letztes Mal auch gesagt.  
EP1R-20-01f | LOSS | rast heran 漏了小行星正朝地球飛來這個預告的關鍵資訊。 | Nächste Folge. Vor sechsundsechzig Millionen Jahren rast ein Asteroid auf die Erde zu.

總結：共 40 條