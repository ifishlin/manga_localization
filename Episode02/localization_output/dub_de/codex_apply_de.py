#!/usr/bin/env python3
"""Codex 定稿審查後的德文改稿：算字數、檢查 (pause)、輸出待套用清單（不動 script.csv）。
用法：python3 apply_de.py EP2_de [--write]  （--write 才把 script.csv 改掉）"""
import csv, sys, pathlib, shutil, datetime
W = pathlib.Path('/Volumes/Fish/personal/fit_en_work')
cnt = lambda s: len(s.replace('(pause) ', '').replace('(pause)', ''))

EP2 = {
 'S01-1b': ("Daneben eine Quittung vom Doc. Darauf die Zeichnung einer kaputten Kamera.", "Codex LOSS：相機是畫上去的"),
 'S02-3':  ("Er schlägt schräg aus Nordosten in ein flaches Meer ein, die heutige Halbinsel Yucatán in Mexiko.", "Codex LOSS：半島、撞進"),
 'S03-3':  ("(pause) Drei Tage weg. Rocky bleibt ein Stein.", "Codex LOSS：三天沒見"),
 'S03-4':  ("Du kippst ihm die Chips hin. Er mampft vergnügt. Erst seine zweite Tüte Chips im Leben.", "Codex UNNATURAL：frisst glücklich→mampft vergnügt"),
 'S03-5':  ("Vor Freude schwingt er den Schwanz hin und her. Die Keule daran ist wie eine Abrissbirne. Im Kampf kann er damit Gegner zerschmettern.", "Codex WRONG：能砸爛（kann），不是每個都被砸爛"),
 'S03-6':  ("(pause) Zwei Schritte zur Seite.", "Codex LOSS：往旁邊"),
 'S04-3':  ("Eine Herde Alamosaurier reckt die Hälse und frisst Blätter aus den Wipfeln, vier Stockwerke hoch.", "Codex LOSS：伸脖子是為了吃葉子"),
 'S04-5':  ("(pause) Keiner passt ganz drauf.", "Codex LOSS：一整隻拍不進"),
 'S05-2':  ("Der Mond ist voller runder Krater. In manchen steht mittendrin ein kleiner Berg.", "Codex LOSS：小山在正中央（後面撞擊坑伏筆）"),
 'S05-6':  ("Dann ein Russe, Morosow. Fünfundzwanzig Jahre Gefängnis, dort brachte er sich elf Sprachen bei. Danach widmete er sich der Astronomie.", "Codex UNNATURAL：begann mit Astronomie→widmete sich"),
 'S05-8':  ("Damals schrieb ein Dekan in Harvard: Ein sechzehn Kilometer großer Brocken könnte alles Leben auf der Erde auslöschen.", "Codex UNNATURAL：十六公里大的石頭"),
 'S07-1':  ("Hinter dem Horizont, unsichtbar für dich: Noch vor dem Aufprall presst der Asteroid die Luft vor sich zusammen, bis sie Tausende Grad heiß ist. Riesige Mengen Meerwasser verdampfen sofort.", "Codex UNNATURAL：壓縮與升溫分開說"),
 'S07-2':  ("Sechzehn Kilometer pro Sekunde, rein in den Meeresboden. So hart, dass der Fels nicht nur zerbricht, sondern fließt wie Wasser.", "Codex UNNATURAL：nicht nur…sondern"),
 'S07-5':  ("Dann schießt in der Mitte eine Säule hoch, höher als der Everest. Im Pool dauert das Sekunden, hier ganze zehn Minuten. Minuten später stürzt sie ein, übrig bleibt ein Ring aus Bergen.", "Codex LOSS：幾分鐘後才垮"),
 'S07-9':  ("Ein Fels, schwer wie ein Berg. Sein ganzer Schwung wird schlagartig zu Hitze. Heißer als die Sonnenoberfläche. Die Luft wird zum Feuerball und rast nach außen.", "Codex LOSS：速度全部變成熱（Schwung）"),
 'S07-10': ("Eine Druckwelle rast mit sechzehnhundert Stundenkilometern in alle Richtungen. Forscher sagen, auf der Erde taugt nur eine Wasserstoffbombe zum Vergleich. Doch der Einschlag ist zig Millionen Mal stärker.", "Codex WRONG：勉強能比，不是威力接近"),
 'S08-3':  ("Eine Zeichnung: Würde er heute dort einschlagen, wären die Leute in Texas tot, die in New York taub, und selbst in Argentinien zersprängen die Fenster.", "Codex UNNATURAL：地名→die Leute in"),
 'S09-1':  ("Du überlegst. (pause) Was juckt mich das? Foto im Kasten, ab nach Hause.", "Codex TTS：反問加問號"),
 'S10-6':  ("(pause) Doch selbst Rocky hängt dich ab.", "Codex LOSS：連甲龍都（用 Rocky 省字）"),
 'c4fa9da': ("Beim Fallen reiben sie sich weit oben an der Luft, jede einzelne glüht. Unten sind sie nicht mehr heiß. Aber Hunderte Millionen glühen zugleich am Himmel und machen ihn zum Backofen auf höchster Stufe. So brennt ein Wald nach dem anderen. Ob alle Wälder der Welt gleichzeitig brannten, darüber streiten Forscher bis heute.", "Codex LOSS：一起燒（gleichzeitig）"),
 'S11-5':  ("Pachycephalosaurus: Kopf runter, blind los. Rums.", "Codex LOSS：低著頭猛衝"),
 'S11-8b': ("Die Großen rennen. Die Kleinen? Ab ins Loch, sicher.", "Codex WRONG：鑽進洞就沒事，不是把自己埋起來"),
 'ca5fadb': ("Du stoppst, schaust dich um. Links ein schmaler Pfad zur großen Höhle. Rechts ein breiter Weg.", "Codex LOSS：先停下來"),
 'c48bb30': ("Du packst Rocky am Schwanz, willst ihn zum Pfad zerren. (pause) Fünf Tonnen. Er rührt sich keinen Zentimeter.", "Codex WRONG：硬拖但沒拖動"),
 'cbf5500': ("Da stürmt ein T. rex aus dem Rauch. Auch er ist in Panik und rennt kreuz und quer. (pause) Er sieht dich an, als wollte er fragen: Wohin?", "Codex UNNATURAL：補動詞"),
 'c4f8673': ("Beine wie Säulen stampfen an euch vorbei, mitten zwischen euch und den T. rex. Der muss umkehren und haut ab.", "Codex LOSS：擋在中間、只好掉頭"),
 'c734114': ("Du hockst dich hin, Blick in Rockys Augen: Hier lang.", "Codex LOSS：看著牠的眼睛"),
 'c3dd0ea': ("Er stutzt, (pause) dann folgt er dir endlich. Hättest du doch gleich mit ihm geredet!", "Codex UNNATURAL：早知道用講的"),
 'S12-2':  ("Da dröhnt von Süden ein Knall. Die Ohren pfeifen, die Luft bebt. Die Druckwelle, der Überschallknall. Erst zweieinhalb Stunden nach dem Einschlag ist er in Hell Creek. (pause) Der Schall braucht durch die Luft am längsten.", "Codex WRONG：比的是到達時間，不是介質"),
 'c773c12': ("Blick auf den Knopf, dann auf Rocky. (pause) Du steckst ihn zurück in den Rucksack.", "Codex LOSS：塞回背包"),
 'c18b633': ("Heißer Föhnwind am Eingang. Rocky kauert sich hin. Du setzt dich, lehnst dich an ihn.", "Codex LOSS：坐下；rollt sich ein 像捲成球"),
 'S13-2':  ("Keine Stunde später rollen Wellen, höher als Hochhäuser, über die Golfküste nach Mexiko und in die Südstaaten.", "Codex LOSS：衝進陸地"),
 'S13-3':  ("Weit im Inland drückt das Beben Flusswasser stromaufwärts: eine Wasserwand, zwei Stockwerke hoch.", "Codex UNNATURAL：Flüsse→Flusswasser"),
 'S13-6':  ("Das Öl brennt. Dichter schwarzer Rauch steigt über die Wolken. Kein Regen wäscht ihn aus. Wie schwarzer Lack auf der Erde. Dazu der Rauch der Waldbrände. Jahrelang kommt kaum Sonnenlicht durch.", "Codex UNNATURAL：黑煙往上飄"),
 'S13-8':  ("Selbst Tropeninseln haben nur ein Zehntel Licht. Kalt heißt kaum Verdunstung, achtzig Prozent weniger Regen, fast überall Wüste. Nichts wächst. Erst verhungern die Pflanzenfresser, dann fehlt den Fleischfressern Futter.", "Codex WRONG：肉食恐龍是沒東西吃，不是直接餓死"),
 'S13-13': ("Die Erdschicht von damals siehst du heute noch ganz oben im Fels von Hell Creek.", "Codex UNNATURAL：Schicht dieses Tages 直譯"),
 'S13-14': ("Weißt du noch? Nanotyrannus und Triceratops.", "Codex TTS：問號分開，免得像在呼喚"),
 'S14-1':  ("Woher weiß man das nach sechsundsechzig Millionen Jahren? Neunzehnhundertachtzig fanden zwei Forscher, Vater und Sohn, weltweit in einer dünnen Schicht seltenes Iridium. Ihr Schluss: Von einem Asteroiden.", "Codex LOSS：小行星帶來的（因果）"),
 'S14-4':  ("Hundertachtzig Kilometer breit, halb unterm Festland, halb unterm Meer, darüber ein Kilometer Fels. Von oben siehst du nichts. Nur am Rand liegt ein Ring natürlicher Brunnen.", "Codex UNNATURAL：unter Land；unter einem Kilometer 像不到一公里"),
 'S14-6':  ("Die Analyse des Gesteins vom Einschlag zeigte: Der Asteroid war dunkel und kohlenstoffreich. Er kam von jenseits der Jupiterbahn.", "Codex LOSS：化驗岩石的過程"),
 'S14-7':  ("(pause) Aber da war noch was. Fast zeitgleich gab es in Indien einen gewaltigen Vulkanausbruch. Manche Forscher sagen, er trug zum Aussterben bei.", "Codex WRONG：火山爆發不是一座巨型火山"),
 'S15-1':  ("Wieder da, gibst du dem Doc das Foto. Er ist überglücklich.", "Codex WRONG：回來以後，不限定在家"),
}

EP1 = {
 'EP1R-02-N03': ("Zweitens, ein Brief. Dir fehlen Punkte. Zwei Jahre Verspätung. (pause) Und wer sorgt sich am meisten um dich? Jemand vom Prüfungsamt.", "Codex LOSS：系辦的「人」（照字幕 Jemand vom Prüfungsamt）"),
 'EP1R-04-N07': ("Lektion zwei. Am schnellsten ist nicht das Größte, nicht das Kleinste, sondern das Mittelgroße, etwa neunzig Kilo. Ab zweitausendsiebenhundert Kilo bremst das Gewicht.", "Codex LOSS：中等體型（與 13-05f 呼應）"),
 'EP1R-04-N10': ("Du schlenderst, scrollst am Handy. Der Doc startet die Stoppuhr gar nicht erst.", "Codex UNNATURAL：邊走邊滑；startet die Stoppuhr"),
 'EP1R-04-N11': ("Lektion drei. Je schneller, desto schwerer die Kurve. Zwei von drei Mal entkommt die Antilope dem Gepard.", "Codex WRONG：三次裡逃掉兩次，不是三隻逃掉兩隻"),
 'EP1R-04-N14': ("Vor dem Start schiebt dir der Doc drei Dinge zu. Kamera, Probenbeutel und einen wild verklebten Knopf.", "Codex LOSS：推過來；纏得亂七八糟"),
 'EP1R-04-18f': ("Die Maschine reagiert nicht. Der Doc haut kräftig drauf.", "Codex LOSS：拍的是機器不是拉桿"),
 'EP1R-06-02': ("Heiß und schwül. Die Erde war viel wärmer, selbst die Pole ohne großes Eis. Und wer begrüßt dich zuerst? Die Mücken. (pause) Sechsundsechzig Millionen Jahre, und Mücken sind noch genau dieselben.", "Codex WRONG：沒有大冰原，不是完全沒有極冠"),
 'EP1R-08-08': ("Hier leben nicht nur Dinos. Im Fluss Krokodile, Schildkröten, Fische. Im hohen Gras Eidechsen und Schlangen, in den Bäumen Vögel. Am Boden wuseln kleine Säugetiere. (pause)", "Codex WRONG：草叢不是灌木叢"),
 'EP1R-08-11d': ("Neunzehnhundertzwei fand man hier das erste Skelett eines T. rex.", "Codex WRONG：第一具骨骸"),
 'EP1R-09-01': ("Du schaust runter. Neben deinem Schuh ein Fußabdruck, so lang wie dein Bein. Drei Zehen. Am Rand sickert noch Wasser nach.", "Codex LOSS：低頭；泥巴滲水"),
 'EP1R-09-06d': ("Groß wie eine Giraffe, schwer wie ein Elefant, etwa acht Tonnen. Ein Biss knackt sogar die Knochen eines Triceratops. Und du reichst ihm bis zum Knie.", "Codex TTS：去掉連字號複合詞（拼法保留 Triceratops）"),
 'EP1R-09-07d': ("Dir fällt ein Artikel auf dem Handy ein. Drei Tipps, um einem T. rex zu entkommen. Sogar offline! Du fühlst dich schlau.", "Codex UNNATURAL：einen T. rex überleben 歧義"),
 'EP1R-09-09': ("Die Farne täuschen seine Augen, aber nicht seine Nase. Ein T. rex kann extrem gut riechen.", "Codex WRONG：riecht gut 像聞起來很香"),
 'EP1R-10-02': ("Erst mal der Spruch: Nicht bewegen, dann sieht er dich nicht. Das stammt aus Jurassic Park. Wissenschaftlich ist da gar nichts dran.", "Codex TTS：Erstens 沒有 Zweitens，改成引語"),
 'EP1R-10-03': ("Die Augen zeigen nach vorn. Die Blickfelder überlappen um rund fünfundfünfzig Grad, mehr als beim Adler.", "Codex UNNATURAL：兩個視野互相重疊"),
 'EP1R-11-02': ("Doch dann wird er langsamer. Er ist zu schwer zum Rennen. Dabei würden ihm die Beinknochen brechen.", "Codex UNNATURAL：Gewicht kann nicht rennen"),
 'c7ef3d7':     ("Doppelt so dicke Knochen halten aber nur viermal so viel aus. Jeder Knochen trägt also das Doppelte.", "Codex WRONG：只變強四倍的邏輯"),
 'EP1R-12-09d': ("Größere Tiere brauchen stärkere Beinmuskeln und Beinknochen, zum Stehen, Gehen, Rennen. Irgendwann ist Rennen physikalisch unmöglich.", "Codex WRONG：更強的腿肌腿骨，不是更多根"),
 'EP1R-12-11d': ("Kaum ein Tier hatte je anteilig so viel Beinmuskulatur wie der T. rex. Nützt nichts. Schneller als Powerwalking, und die Knochen brechen. (pause)", "Codex UNNATURAL：Beinmuskulatur"),
 'EP1R-12-15d': ("Wie schnell ist ein T. rex? Zweitausendsiebzehn schätzte die Forscherin Hirt das Tempo von Tieren nur aus dem Gewicht.", "Codex LOSS：算的是各種動物"),
 'EP1R-12-16':  ("Ergebnis: Kleine sind langsam, Große auch. Am schnellsten sind die Mittelgroßen. Dinos über zweitausendsiebenhundert Kilo kann ein fitter junger Mensch wohl abhängen.", "Codex UNNATURAL：die Mitte→die Mittelgroßen"),
 'ce76e78':     ("Ob Frettchen oder Nashorn, alle laufen nach derselben Regel. Das Tempo hängt von Beinlänge und Schrittlänge ab.", "Codex UNNATURAL：主詞明確"),
 'EP1R-12-19':  ("Miss, wie hoch der Hintern ist und wie lang die Schritte sind, so schätzt du das Tempo. Wie beim Pendel: Die Länge verrät, wie schnell es schwingt. Aber der Fehler kann groß sein.", "Codex UNNATURAL：步幅說法；估算不是確定"),
 'EP1R-12-21':  ("Zweitausendzwanzig kombinierte ein Team mehrere Methoden mit neuen Fossilfunden und schätzte das Tempo von über siebzig Dinoarten. Manche hatten lange Beine, um weit zu gehen, ohne müde zu werden.", "Codex UNNATURAL：plus；langen Beine 主體"),
 'EP1R-12-26d': ("Egal wie, eins ist sicher: Ein T. rex beschleunigt langsam und dreht noch langsamer. Wer gut zu Fuß ist, schlägt Haken und hängt ihn wohl ab.", "Codex UNNATURAL：mit Haken abhängen"),
 'EP1R-13-05f': ("Dir fällt ein, was der Doc sagte, als du gähntest. Am schnellsten ist nicht das Größte, sondern das Mittelgroße.", "Codex LOSS：突然想起"),
 'EP1R-14-16':  ("Nicht wegen dir. Insekten und Vögel verstummen. Die drei drehen sich nicht mal um. (pause) Da begreifst du: Sie haben dich nie gejagt. Sie fliehen.", "Codex LOSS：不是在追你的反轉"),
 'EP1R-15-03':  ("Ein Forscher namens Wilson untersucht, wie Tiere rennen. Er hat Geparden, Löwen und ihrer Beute Sensoren verpasst: Wie schnell laufen sie, wie nehmen sie Kurven?", "Codex UNNATURAL：Kurven messen"),
 'EP1R-15-10n': ("Trick zwei. Ist er fast dran, nur noch zwei, drei Schritte: Vollbremsung, Haken, Sprint. Er ist zu schnell zum Bremsen und muss einen weiten Bogen laufen. Das bringt dir ein, zwei Schritte.", "Codex LOSS：再衝出去；大圈"),
 'EP1R-16-P01': ("Du rennst. Unter dir nur Schlamm. Links und rechts Bäume, drei Stockwerke hoch.", "Codex LOSS：兩旁的樹"),
 'EP1R-16-04':  ("Du landest und rennst weiter. Du hörst ihn hinter dir keuchen. (pause) Sein Atem riecht nach ewig nicht geputzten Zähnen.", "Codex UNNATURAL：es/es 指涉混亂"),
 'EP1R-16-07d': ("Noch ein Haken, vorbei. Bei Tempo dreiundfünfzig kriegt er die Kurve nicht.", "Codex UNNATURAL：geht keine Kurve"),
 'EP1R-16-10d': ("Menschen sind geborene Langstreckenläufer. Halt nur länger durch. (pause) Nur fehlen dir sogar die Leistungspunkte in Sport.", "Codex LOSS：體育學分"),
 'EP1R-18-N03': ("Das Foto ist noch da. (pause) Aber ob man das Ding noch Kamera nennen kann?", "Codex LOSS：不太算是相機的輕描淡寫"),
 'EP1R-18-N07': ("Dann holt er den nächsten Auftrag raus.", "Codex UNNATURAL：zückt 要配具體物件"),
 'EP1R-18-N09': ("Nächstes Mal zahlt er bestimmt, sagt der Doc. (pause) Hat er letztes Mal auch gesagt.", "Codex LOSS：一定"),
 'EP1R-20-01f': ("Nächste Folge. Vor sechsundsechzig Millionen Jahren rast ein Asteroid zur Erde.", "Codex LOSS：朝著地球"),
}
REJECT = {
 'EP1_de': {'EP1R-14-09': '拼法改 Pachyzephalosaurus：英文母語聲音念 z 也不會變德語 ts，收益未證實，標準拼法保留',
            'EP1R-14-12d': '拼法改 Strutiomimus：同上，保留 Struthiomimus',
            'EP1R-14-17d': '拼法改 Trizeratops：同上，保留 Triceratops'},
 'EP2_de': {},
}

job = sys.argv[1]
D = EP2 if job == 'EP2_de' else EP1
d = W / job
rows = list(csv.DictReader(open(d / 'script.csv', encoding='utf-8')))
cur = {r['cid']: r for r in rows}
problems = 0
out = []
for cid, (text, why) in D.items():
    c = cur[cid]; bud = int(c['budget_chars']); lim = int(bud * 0.9)
    n = cnt(text)
    p_old = c['text'].count('(pause)'); p_new = text.count('(pause)')
    flag = []
    if n > lim: flag.append(f'OVER lim={lim}')
    if p_old != p_new: flag.append(f'PAUSE {p_old}->{p_new}')
    if text == c['text']: flag.append('SAME')
    if flag: problems += 1
    print(f"{cid:12s} {c['chars']:>4}->{n:<4} /{bud} {'  '.join(flag)}")
    out.append({'cid': cid, 'old': c['text'], 'new': text, 'chars': n, 'budget_chars': bud, 'note': why})
print('cells:', len(D), 'problems:', problems, 'rejected:', len(REJECT[job]))
if '--write' in sys.argv and problems == 0:
    stamp = datetime.date.today().strftime('%Y%m%d')
    with open(d / f'codex_changes_{stamp}.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['cid', 'old', 'new', 'chars', 'budget_chars', 'note'])
        w.writeheader(); w.writerows(out)
    print('wrote', d / f'codex_changes_{stamp}.csv')
if '--apply' in sys.argv and problems == 0:
    shutil.copy(d / 'script.csv', d / f'script.before_codex_{datetime.date.today().strftime("%Y%m%d")}.csv')
    for r in rows:
        if r['cid'] in D:
            text, why = D[r['cid']]
            r['text'] = text; r['chars'] = str(cnt(text))
            r['note'] = (r['note'] + '；' if r['note'] else '') + why
    with open(d / 'script.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['cid', 'text', 'chars', 'budget_chars', 'note'])
        w.writeheader(); w.writerows(rows)
    print('APPLIED to', d / 'script.csv')
