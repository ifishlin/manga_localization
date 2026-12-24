# EP2 德文配音稿 Codex 定稿審查（2026-12-23，gpt-6.3-astra）

請求：EP2_de/prompt.txt（整份 script.csv + 中文 + TTS 政策），回覆如下。採用與否見 codex_changes_20261223.csv；拒絕的在 apply_de.py 的 REJECT。

S01-1b | LOSS | mit einer kaputten Kamera drauf 沒有明確交代壞相機是畫上去的。 | Daneben eine Quittung vom Doc. Darauf die Zeichnung einer kaputten Kamera.  
S02-3 | LOSS | 漏了猶加敦是半島，也把撞進淺海的動作弱化了。 | Er schlägt schräg aus Nordosten in ein flaches Meer ein, wo heute die Halbinsel Yucatán in Mexiko liegt.  
S03-3 | LOSS | 漏了三天沒見的鋪墊，削弱了石頭依然是石頭的笑點。 | (pause) Drei Tage später. Rocky bleibt ein Stein.  
S03-4 | UNNATURAL | er frisst glücklich 不太像德語描述動物吃得開心的說法。 | Du kippst ihm die Chips hin. Er mampft vergnügt. Erst seine zweite Tüte Chips im Leben.  
S03-5 | WRONG | zerschmettert sie jeden Gegner 把能砸爛對手說成每個對手都會被砸爛。 | Vor Freude schwingt er den Schwanz hin und her. Die Keule daran ist wie eine Abrissbirne. Im Kampf kann er damit Gegner zerschmettern.  
S03-6 | LOSS | 漏了往旁邊閃避的方向。 | (pause) Zwei Schritte schräg zurück.  
S04-3 | LOSS | 漏了阿拉莫龍伸長脖子是為了吃葉子。 | Eine Herde Alamosaurier reckt die Hälse in die Wipfel und frisst dort Blätter. Etwa vier Stockwerke über dem Boden.  
S04-5 | LOSS | Passt immer noch nicht 沒說出連一整隻都拍不進去的笑點。 | (pause) Kein einziger passt ganz drauf.  
S05-2 | LOSS | 漏了小山位於坑的正中央，這是後面解釋撞擊坑的重要伏筆。 | Der Mond ist voller runder Krater. In manchen steht genau in der Mitte ein kleiner Berg.  
S05-6 | UNNATURAL | begann er mit Astronomie 搭配生硬，聽起來像開始修一門課。 | Dann ein Russe, Morosow. Er saß fünfundzwanzig Jahre im Gefängnis und brachte sich dort elf Sprachen bei. Danach widmete er sich der Astronomie.  
S05-8 | UNNATURAL | Ein Stein von sechzehn Kilometern 缺少尺寸描述，也沒交代撞擊這個條件。 | Damals schrieb ein Dekan in Harvard: Ein sechzehn Kilometer großer Brocken könnte beim Einschlag alles Leben auf der Erde auslöschen.  
S07-1 | UNNATURAL | die Luft zusammenpressen auf Tausende Grad 把壓縮和升溫接成了不自然的動詞搭配。 | Hinter dem Horizont, unsichtbar für dich: Noch vor dem Aufprall presst der Asteroid die Luft vor sich so stark zusammen, dass sie mehrere tausend Grad heiß wird. Riesige Mengen Meerwasser verdampfen sofort.  
S07-2 | UNNATURAL | dass 從句中的 nicht nur bricht 突然跳回主句 er fließt，句法斷裂。 | Mit sechzehn Kilometern pro Sekunde kracht er in den Meeresboden. So hart, dass der Fels nicht nur zerbricht, sondern wie Wasser fließt.  
S07-5 | LOSS | 漏了岩柱升起後又過了幾分鐘才倒塌。 | Dann schießt in der Mitte eine Säule hoch, höher als der Everest. Im Pool dauert das Sekunden, hier ganze zehn Minuten. Wenige Minuten später stürzt die Säule ein. Übrig bleibt ein Ring aus Bergen.  
S07-9 | LOSS | Wucht 只表達撞擊威力，漏了運動能量全部轉為熱的科普重點。 | Ein Fels, schwer wie ein Berg. Beim Aufprall wird all seine Bewegungsenergie sofort zu Hitze. Heißer als die Sonnenoberfläche. Die Luft wird zum Feuerball und rast nach außen.  
S07-10 | WRONG | kommt dem nahe 表示威力接近，與後面相差好幾千萬倍的說法衝突。 | Eine Druckwelle rast mit sechzehnhundert Stundenkilometern in alle Richtungen. Laut Forschern lässt sich das auf der Erde allenfalls mit einer Wasserstoffbombe vergleichen. Doch der Einschlag ist zig Millionen Mal stärker.  
S08-3 | UNNATURAL | Texas tot, New York taub 把地名直接當成死傷者，德語聽起來突兀。 | Die Skizze zeigt: Schlägt er heute dort ein, tötet die Druckwelle Menschen in Texas und macht Menschen in New York taub. Selbst in Argentinien zerspringen Fenster.  
S09-1 | TTS | Was juckt mich das 用句點容易讓反問語氣消失。 | Du überlegst. (pause) Was juckt mich das? Foto im Kasten, ab nach Hause.  
S10-6 | LOSS | 漏了「連甲龍都」的反差，削弱了前一格鋪好的笑點。 | (pause) Sogar der Ankylosaurus hängt dich ab.  
c4fa9da | LOSS | 最後漏了「同時」燃燒，改變了科學家爭論的問題。 | Hoch oben bringt die Luftreibung jede einzelne der fallenden Perlen zum Glühen. Am Boden sind sie nicht mehr heiß. Doch wenn Hunderte Millionen zugleich glühen, wird der Himmel zum Backofen auf höchster Stufe. So brennt ein Wald nach dem anderen. Ob alle Wälder der Welt gleichzeitig brannten, darüber streiten Forscher bis heute.  
S11-5 | LOSS | 漏了腫頭龍低頭猛衝的動作，讓撞上東西的笑點少了鋪墊。 | Der Pachycephalosaurus. Kopf runter und blind los. Rums.  
S11-8b | WRONG | buddeln sich ein 是把自己埋起來，原文是鑽進洞裡就安全了。 | Die Großen rennen. Die Kleinen? Ab ins Loch. Gerettet.  
ca5fadb | LOSS | 漏了主角先停下腳步才觀察岔路的動作。 | Du bleibst stehen und schaust dich um. Links ein schmaler Pfad zur großen Höhle. Rechts ein breiter Weg.  
c48bb30 | WRONG | zerrst ihn zum Pfad 聽起來已經把石頭拖到小路，與後面一公分都沒動矛盾。 | Du packst Rocky am Schwanz und versuchst, ihn auf den Pfad zu zerren. (pause) Fünf Tonnen. Er rührt sich keinen Zentimeter.  
cbf5500 | UNNATURAL | Auch er in Panik, rennt 缺少動詞，逗號也錯誤切開了主詞和謂語。 | Da stürmt ein T. rex aus dem Rauch. Auch er ist in Panik und rennt kreuz und quer. (pause) Er sieht dich an, als wollte er fragen: Wohin?  
c4f8673 | LOSS | 沒有清楚表達龍群擋住了去路，迫使暴龍掉頭。 | Beine wie Säulen stampfen an euch vorbei. Die Herde schiebt sich zwischen euch und den T. rex. Der muss umkehren und haut ab.  
c734114 | LOSS | schaust Rocky an 只表示看著牠，漏了與牠對視的動作。 | Du hockst dich hin und siehst Rocky in die Augen. Hier lang.  
c3dd0ea | UNNATURAL | Hättest du gleich reden sollen 不像德語自然表達早知道就直接跟牠說的語氣。 | Er stutzt, (pause) dann folgt er dir endlich. Hättest du doch gleich mit ihm geredet!  
S12-2 | WRONG | Schall ist in der Luft am langsamsten 容易被理解成比較聲音在不同介質中的速度，原文是在比較各種撞擊效應的抵達時間。 | Vom Südhorizont ein gewaltiger Knall. Dir klingeln die Ohren, die Luft bebt. Die Druckwelle des Einschlags. Erst nach rund zweieinhalb Stunden erreicht der Überschallknall Hell Creek. (pause) Der Schall braucht durch die Luft am längsten.  
c773c12 | LOSS | steckst den Knopf weg 沒交代把按鈕放回背包，漏了主角決定留下來的具體動作。 | Du schaust auf den Knopf. Dann auf Rocky. (pause) Du steckst den Knopf zurück in den Rucksack.  
c18b633 | LOSS | 漏了主角坐下的動作，rollt sich ein 也容易讓人想像甲龍捲成球。 | Heiß wie aus dem Föhn weht es rein. Rocky kauert sich hin. Du setzt dich und lehnst dich an ihn.  
S13-2 | LOSS | schlagen an die Golfküste 只說巨浪拍岸，漏了海水衝進陸地的範圍。 | Keine Stunde später rollen Wellen, höher als Hochhäuser, über die Golfküste ins heutige Mexiko und in die Südstaaten.  
S13-3 | UNNATURAL | Flüsse stromaufwärts drücken 聽起來像推動整條河，應該說河水倒流。 | Weit im Inland drückt das Beben das Flusswasser stromaufwärts. Eine Wasserwand, über zwei Stockwerke hoch.  
S13-6 | UNNATURAL | Das Öl verbrennt zu dickem Rauch, höher als die Wolken 的高度描述懸空，也漏了黑煙向上飄的動作。 | Das Öl brennt. Dichter schwarzer Rauch steigt über die Wolken. Kein Regen wäscht ihn aus. Wie schwarzer Lack auf der Erde. Dazu der Rauch der Waldbrände. Jahrelang kommt kaum Sonnenlicht durch.  
S13-8 | WRONG | 原文說肉食恐龍接著失去食物，德文卻直接說牠們也餓死了。 | Selbst auf Tropeninseln nur ein Zehntel des üblichen Sonnenlichts. In der Kälte verdunstet kaum Wasser. Achtzig Prozent weniger Regen. Fast überall Wüste. Nichts wächst. Erst verhungern die Pflanzenfresser, dann fehlt den Fleischfressern die Beute.  
S13-13 | UNNATURAL | Die Schicht dieses Tages 是生硬的直譯，聽不出這是當天留下的地層。 | Noch heute siehst du im Gestein von Hell Creek ganz oben die Erdschicht von jenem Tag.  
S13-14 | TTS | Weißt du noch 後面只接逗號，容易把兩個恐龍名字讀成正在呼喚的對象。 | Erinnerst du dich an Nanotyrannus und Triceratops?  
S14-1 | LOSS | 漏了銥在地球上罕見的限定，以及科學家推論銥是由小行星帶來的因果關係。 | Woher weiß man das nach sechsundsechzig Millionen Jahren? Neunzehnhundertachtzig fanden zwei Forscher, Vater und Sohn, weltweit in einer dünnen Schicht viel Iridium. Auf der Erde selten. Ihr Schluss: Ein Asteroid brachte es mit.  
S14-4 | UNNATURAL | halb unter Land 不自然，unter einem Kilometer Fels 也容易聽成不到一公里。 | Hundertachtzig Kilometer breit, halb unterm Festland, halb unterm Meeresboden. Darüber ein Kilometer Gestein. Du stehst drauf und siehst nichts davon. Nur am Rand ein Ring aus natürlichen Brunnen.  
S14-6 | LOSS | 漏了科學家化驗撞擊岩石才得出結論的過程。 | Die Analyse des Gesteins vom Einschlag zeigte: Der Asteroid war dunkel und kohlenstoffreich. Er kam von jenseits der Jupiterbahn.  
S14-7 | WRONG | Riesenvulkan 把規模巨大的火山爆發變成一座巨型火山，half beim Aussterben mit 也不自然。 | (pause) Aber da war noch was. Fast zeitgleich gab es in Indien einen gewaltigen Vulkanausbruch. Laut manchen Forschern trug er zum Aussterben der Dinos bei.  
S15-1 | WRONG | Zu Hause 把回來以後限定成在家裡交照片，原文沒有指定交付地點。 | Du bist zurück und gibst dem Doc das Foto. Er ist überglücklich.  

總結：共 42 條