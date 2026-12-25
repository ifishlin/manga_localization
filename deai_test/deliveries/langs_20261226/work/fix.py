"""套用改句翻譯與字幕 cue 手動歸屬 → EPx_filled.csv"""
import csv, re, sys, collections
e = sys.argv[1]
M = f'/Volumes/Fish/personal/manga_localization/Episode0{e}/localization_output'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig', newline='')))
base = rd(f'EP{e}_base.csv')
by = collections.defaultdict(list)
for r in rd(f'{M}/narration_en_by_cell.csv'):
    r['lid'] = re.sub(r'\s*\(\d/\d\)$', '', r['line_id']); by[r['cell']].append(r)
cues = {}
for loc, k in (('ja-JP', 'ja'), ('de-DE', 'de'), ('es-419', 'es')):
    cues[k] = {c['cue_id']: c['subtitle_text'].replace('\n', ' ') for c in rd(f'{M}/subtitles/drafts/{loc}_draft.csv')}
def cue_join(k, pref):
    """pref: cue id 前綴清單或完整 cue id"""
    out = []
    for p in pref:
        if p in cues[k]: out.append(cues[k][p]); continue
        ids = sorted([c for c in cues[k] if c.startswith(p + '.')], key=lambda x: int(x.split('.')[-1]))
        out += [cues[k][c] for c in ids]
    return ' '.join(out)
# (row id) -> dict(en=..., ja=..., de=..., es=..., note=...)；值若為 ('cl', 1) 表示沿用該舊行；('cues', [...]) 表示沿用 cue
K = {}
if e == '1':
    K['EP1R-06-06r#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文只刪「剛好」，意思不變，沿用舊稿')
    K['EP1R-06-11d#1'] = dict(en="You're still kicking yourself when you hear running water. (pause) Finally, one good thing today.",
        ja='まだ悔やんでいると 水の音 やっと今日初めての朗報だ', de='Du ärgerst dich noch, da hörst du Wasser rauschen. Endlich mal was Gutes heute.', es='Todavía te lamentas cuando oyes agua correr. Por fin, algo bueno hoy.', note='中文改「你還在懊惱，就聽到了水聲」')
    K['EP1R-09-02d#1'] = dict(en="You look for the next footprint. But there isn't one. (pause) Whatever left it stopped right here.",
        ja='次の足跡を探す でも次はない 足跡の主は ここで止まった', de='Du suchst den nächsten Fußabdruck. Aber es gibt keinen. Wer ihn hinterlassen hat, ist hier stehen geblieben.', es='Buscas la siguiente huella. Pero no hay ninguna. El que la dejó se detuvo justo aquí.', note='中文改「留下腳印的那傢伙，就停在這裡」')
    K['EP1R-09-10#1'] = dict(en="Tip two: if you don't move, it can't see you. That one's the movies lying to you again. A T. rex might even see better than an eagle.",
        ja='秘訣その２ じっとしてれば ヤツには見えない これも 映画のウソだ ティラノサウルスの視力は ワシ以上かもしれない', de='Tipp zwei: Wenn du dich nicht bewegst, sieht dich der T. rex nicht. Auch das ist eine Lüge aus dem Kino. Ein T. rex sieht vielleicht sogar besser als ein Adler.', es='Truco dos: si no te mueves, no te puede ver. Otra mentira de las películas. El T. rex quizá vea incluso mejor que un águila.', note='中文改「這一招，又是電影在騙你」')
    K['EP1R-10-04#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文「所以啊」改「這樣一來」，意思不變，沿用舊稿')
    K['EP1R-10-05#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文只換說法，意思不變，沿用舊稿')
    K['EP1R-11-05d#1'] = dict(en="The photo's a little blurry, but it's clearly a T. rex. (pause) Mission half done. Now you just need the tooth.",
        ja='少しブレたが ティラノサウルスと分かる 任務は半分完了 あとは歯だ', de='Das Foto ist etwas verwackelt, aber man erkennt den T. rex. Auftrag zur Hälfte erledigt. Fehlt noch ein Zahn.', es='La foto salió algo borrosa, pero se nota que es un T. rex. Media misión cumplida. Falta un diente.', note='中文改「任務完成一半，還差一顆牙齒」')
    K['EP1R-12-16#2'] = dict(en=('cl', 2), ja=('cc', 2), de=('cc', 2), es=('cc', 2), note='中文只調語序，意思不變，沿用舊稿')
    K['ce76e78#1'] = dict(en="noticed something: from a ferret to a rhino, how fast an animal runs follows the same rule. It comes down to how long its legs are and how far each stride goes.",
        ja='あることに気づいた フェレットでもサイでも 速さは同じ法則に従う 脚の長さと 歩幅で決まる', de='etwas entdeckt: Ob Frettchen oder Nashorn, wie schnell ein Tier läuft, folgt derselben Regel. Es hängt von der Beinlänge ab und davon, wie weit ein Schritt reicht.', es='notó algo: del hurón al rinoceronte, la velocidad de un animal sigue la misma regla. Depende del largo de las patas y de lo que avanza cada zancada.', note='中文改「動物跑多快，都有同一套規律，看腿有多長、一步跨多遠」')
    K['EP1R-13-06f#1'] = dict(en="Halfway through that thought, the ferns behind you rustle. (pause)",
        ja='考えていると 背後のシダが動く', de='Mitten im Gedanken bewegt sich der Farn hinter dir.', es='A mitad de ese pensamiento, los helechos detrás de ti se mueven.', note='中文「就在這時」改「想到一半」')
    K['EP1R-14-03#1'] = dict(en="You pat your pocket. Hey, the stun gun's still there. You whip it out and hit the switch.",
        ja='ポケットを探ると スタンガンがあるじゃないか 取り出して スイッチを押す', de='Du greifst in die Tasche: Der Elektroschocker ist ja noch da! Du zückst ihn und drückst den Schalter.', es='Te tocas el bolsillo: ¡la pistola eléctrica sigue ahí! La sacas y aprietas el gatillo.', note='中文改「你一摸口袋，電擊槍還在嘛」')
    K['EP1R-14-16#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文只換說法，意思不變，沿用舊稿')
    K['EP1R-15-02#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文「這時候」改「照理說」，舊稿 This is where 已含此意，沿用')
    K['EP1R-17-07#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文「這時」改「緊接著」，意思不變，沿用舊稿')
    K['EP1R-17-12#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文刪「這時候」，意思不變，沿用舊稿')
    # 跨格行的 cue 分配（只改字幕）
    SUB = {
      'EP1R-04-04f#1': {'ja': ['022-01.1'], 'de': ['022-01.1'], 'es': ['022-01.1']},
      'cffdb77#1': {'ja': ['022-01.2', '022-01.3'], 'de': ['022-01.2', '022-01.3'], 'es': ['022-01.2', '022-01.3']},
      'c884cfa#1': {'ja': ['022-01.4', '022-01.5'], 'de': ['022-01.4', '022-01.5'], 'es': ['022-01.4', '022-01.5']},
      'EP1R-04-N05#1': {'ja': ['023-01.1', '023-01.2', '023-01.3'], 'de': ['023-01.1', '023-01.2', '023-01.3', '023-01.4'], 'es': ['023-01.1', '023-01.2', '023-01.3', '023-01.4']},
      'c47d2a5#1': {'ja': ['023-01.4', '023-01.5', '023-01.6'], 'de': ['023-01.5', '023-01.6', '023-01.7'], 'es': ['023-01.5', '023-01.6', '023-01.7']},
      'EP1R-12-06d#1': {'ja': ['095-01.1', '095-01.2', '095-01.3'], 'de': ['095-01.1', '095-01.2', '095-01.3'], 'es': ['095-01.1', '095-01.2', '095-01.3']},
      'c7ef3d7#1': {'ja': ['095-01.4', '095-01.5', '095-01.6'], 'de': ['095-01.4', '095-01.5', '095-01.6'], 'es': ['095-01.4', '095-01.5', '095-01.6']},
      'EP1R-12-18d#1': {'ja': ['101-01', '101-02.1'], 'de': ['101-01', '101-02.1'], 'es': ['101-01', '101-02.1']},
      'EP1R-13-02b#1': {'ja': ['111-01.1', '111-01.2', '111-01.3'], 'de': ['111-01.1', '111-01.2', '111-01.3'], 'es': ['111-01.1', '111-01.2', '111-01.3']},
      'c0a31e6#1': {'ja': ['111-01.4', '111-01.5'], 'de': ['111-01.4', '111-01.5'], 'es': ['111-01.4', '111-01.5']},
    }
else:
    K['S00-4#1'] = dict(en="There's probably just one question on your mind:", ja='君の頭には たぶん疑問はひとつ', de='Du hast jetzt wohl nur eine Frage:', es='Seguro solo tienes una pregunta en la cabeza:', note='中文改「你心裡大概只有一個問題」')
    K['S02-6#1'] = dict(en="You also pack chips, food, and water. But all of that is for an old friend.", ja='ポテチと食べ物と 水も持っていく でも全部 旧友への差し入れだ', de='Außerdem packst du Chips, Essen und Wasser ein. Aber das ist alles für einen alten Freund.', es='También llevas papitas, comida y agua. Pero todo eso es para un viejo amigo.', note='中文改「不過這些，全都是要帶給一位老朋友的」')
    K['S04-3#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文只改譯名寫法（阿拉摩龍），外語不變')
    K['S07-9#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文只換說法，意思不變，沿用舊稿')
    K['S08-1#1'] = dict(en="You've never wanted to read the survival guide as badly as you do right now.", ja='今ほど サバイバルガイドを読みたいと思ったことはない', de='Noch nie wolltest du so dringend ins Überlebenshandbuch schauen wie jetzt.', es=('cc', 1), note='中文改「你從來沒有一刻，像現在這麼想看」；西文舊稿已是這個意思，沿用')
    K['S11-1#1'] = dict(en=('cl', 1), ja='衝突から約15分後', de='Etwa 15 Minuten nach dem Einschlag', es=('cc', 1), note='中文「撞擊後大約十五分鐘」改「撞擊過了十五分鐘左右」，意思不變；日德舊字幕是兩句合一條，拆開填')
    K['c112af3#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文只改譯名寫法（阿拉摩龍），外語不變')
    K['S12-1#1'] = dict(en="You two climb all the way up to the big cave.", ja='君たちは あの大きな洞窟まで登っていく', de='Ihr klettert bis hinauf zur großen Höhle.', es='Los dos suben hasta esa cueva grande.', note='中文「終於爬到」改「一路爬到」')
    K['S12-2#1'] = dict(en="You've barely arrived when a huge boom rolls in from the southern horizon. Your ears are ringing, and even the air is shaking.", ja='着いたとたん 南の地平線から ものすごい轟音が響く 耳がキーンと鳴り 空気まで震えている', de='Kaum seid ihr da, dröhnt vom Horizont im Süden ein gewaltiger Knall herüber. Dir klingeln die Ohren, und sogar die Luft vibriert.', es='Apenas llegan, un estruendo enorme llega desde el horizonte, al sur. Te zumban los oídos y hasta el aire vibra.', note='中文「這時候」改「才剛到」')
    K['S12-2#2'] = dict(en="It's the shock wave from the impact: a sonic boom. It took about two and a half hours to reach Hell Creek.", ja='衝突の衝撃波だ つまりソニックブーム 約２時間半かけて やっとヘルクリークに届いた', de='Das ist die Druckwelle des Einschlags, ein Überschallknall. Sie hat etwa zweieinhalb Stunden bis Hell Creek gebraucht.', es='Es la onda de choque del impacto: el estampido sónico. Tardó unas dos horas y media en llegar a Hell Creek.', note='中文改「它走了兩個半小時左右，才傳到地獄溪」')
    K['S13-16#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文「對了，書上還說」改「書上還有一條提醒」，舊稿已是「書上也說」的意思，沿用')
    K['S15-1#1'] = dict(en=('cl', 1), ja=('cc', 1), de=('cc', 1), es=('cc', 1), note='中文「開心得不得了」改「開心到不行」，意思不變，沿用舊稿')
    SUB = {
      'S00-4#2': {'de': '„Ich wollte nur meinen Rucksack holen.'},
      'S00-4#3': {'de': 'Wie ist es bloß so weit gekommen?“'},
      'S11-1#2': {'ja': '小さなガラス玉が降りだす', 'de': 'fängt es an, kleine Glasperlen zu regnen.'},
    }
def val(k, v, cid):
    if isinstance(v, tuple):
        if v[0] == 'cl': return by[cid][v[1] - 1]['target_en_us'].strip()
        if v[0] == 'cc': return cue_join(k, [by[cid][v[1] - 1]['lid']])
        return cue_join(k, v[1])
    return v
changes = []
for r in base:
    rid = r['id']
    if rid in K:
        k = K[rid]
        r['en'] = val('en', k['en'], r['cid'])
        for L in ('ja', 'de', 'es'): r['sub_' + L] = val(L, k[L], r['cid'])
        r['note'] = k['note']
        assert r['row_changed'] == '1', rid
    else:
        r['note'] = ''
        assert r['row_changed'] == '0', rid
    if rid in SUB:
        for L, v in SUB[rid].items():
            r['sub_' + L] = cue_join(L, v) if isinstance(v, list) else v
# 檢查
for r in base:
    for c in ('en', 'sub_ja', 'sub_de', 'sub_es'):
        if not r[c]: print('空欄', r['id'], c)
    if r['cell_changed'] == '0':
        for c in ('track_en', 'track_ja', 'track_de'):
            if not r[c]: print('空欄', r['id'], c)
    if '(pause)' in r['en'] and r['en'].count('(pause)') != r['zh'].count('（停）'): print('停不符', r['id'])
    if r['zh'].count('（停）') != r['en'].count('(pause)'): print('停不符', r['id'], r['zh'].count('（停）'), r['en'].count('(pause)'))
with open(f'EP{e}_filled.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(base[0].keys())); w.writeheader(); w.writerows(base)
print('ok', len(base))
