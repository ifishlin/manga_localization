# EP3 劇情順序調整後的 4 格（製作人 2026-12-29 說要配）
T={
'en':{
 '12-01':"Rewind to the plain. The mammoth looks down at you, you look up. Time seems to stop.",
 '15-01':"The moment he lands, the Doc storms into camp. Pot on his head, stun baton in one hand, wrench in the other, ready to duel the whole ice age.",
 '15-03':"Then he sees you: safe by the fire, eating noodles with a crowd. Mammoth? How are you alive? (pause)",
 '15-05':"Back in camp. Doc still there, pot on. The chief eyes him, then you. It clicks. Warm handshake: the kid's dad, at last.",
},
'ja':{
 '12-01':"少し前の草原。見下ろすマンモス、見上げる君。時が止まる。",
 '15-01':"着いた途端、はかせは野営地に突っ込む。頭に鍋、両手にスタンガンとレンチ。氷河期と決闘する顔だ。",
 '15-03':"火のそばで麺をすする君と皆が見えた。マンモスは？なぜ無事？(pause)",
 '15-05':"野営地。はかせは鍋のまま。族長は見比べて悟り、握手。坊やの父さん、やっと迎えに。",
},
'de':{
 '12-01':"Kurz zurück zur Steppe. Das Mammut sieht runter, du hoch. Die Zeit steht still.",
 '15-01':"Kaum gelandet, stürmt der Doc ins Lager. Topf als Helm, Elektroschocker und Schraubenschlüssel erhoben, Miene: Duell mit der Eiszeit.",
 '15-03':"Da sieht er dich: heil am Feuer, Nudeln, Leute ringsum. Mammut? Wie hast du überlebt? (pause)",
 '15-05':"Zurück im Lager. Doc mit Topf. Der Häuptling sieht ihn, dann dich. Aha. Händedruck: Papa des Kleinen, endlich da.",
}}
if __name__=='__main__':
    import csv,re,sys
    rows={r['id']:r for r in csv.DictReader(open('/Volumes/Fish/personal/fit_en_work/langs/EP3/EP3_三語音軌_完成.csv',encoding='utf-8-sig'))}
    col={'en':'en字元上限','ja':'ja字數上限','de':'de字元上限'}
    bad=0
    for lang,d in T.items():
        for k,t in d.items():
            r=rows[k]; lim=int(r[col[lang]]); cap=int(lim*(0.85 if r['估的']=='是' else 0.9))
            L=len(t.replace('(pause) ','').replace('(pause)','')); zp=r['中文'].count('（停）'); tp=t.count('(pause)')
            flags=[]
            if L>cap: flags.append(f'超 {L}>{cap}')
            if zp!=tp: flags.append('pause 數不對')
            if lang!='en' and re.search(r'(?<=\w)-(?=\w)|[—–]',t): flags.append('連字號')
            if lang=='de' and re.search(r'[„“”]|\bSie\b|\bIhr\b|\bIhnen\b',t): flags.append('de 規則')
            if lang=='ja' and '博士' in t: flags.append('博士')
            print(f"{lang} {k}: {L}/{cap} (lim {lim}) {'OK' if not flags else flags}"); bad+=bool(flags)
    print('bad',bad)
    if '--apply' in sys.argv and not bad:
        import importlib.util
        for lang in T:
            p=f'EP3_{lang}_draft.py'; s=open(p,encoding='utf-8').read()
            for k,t in T[lang].items():
                s,n=re.subn(r'^(\s*)"%s": .*,$'%re.escape(k), lambda m: f'{m.group(1)}"{k}": {t!r},'.replace("'",'"') if '"' not in t and "'" not in t else f'{m.group(1)}"{k}": "{t}",', s, count=1, flags=re.M)
                assert n==1,(lang,k)
            open(p,'w',encoding='utf-8').write(s)
        print('drafts updated')
