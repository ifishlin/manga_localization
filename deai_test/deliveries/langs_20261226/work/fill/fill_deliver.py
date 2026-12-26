"""只填 收回/EPx_外語稿.csv 的空 track_* 欄（＋EP1 12-18d 接句修正），補改動清單、報告。"""
import csv, sys, glob, re, importlib, datetime, json
sys.path.insert(0,'.'); import drafts; D=drafts.D
rd=lambda p: list(csv.DictReader(open(p,encoding='utf-8-sig',newline='')))
W='/private/tmp/claude-501/s/144943756547/scratchpad/langs'
F='/Volumes/Fish/personal/fit_en_work/langs'
B={r['cid']:r for r in rd(f'{F}/27格_新預算.csv')}
LANGN={'track_en':'國際版英文音軌','track_ja':'國際版日文音軌','track_de':'國際版德文音軌'}
def nw(t): return len(t.replace('(pause)','').split())
def nc(t): return len(t.replace('(pause) ','').replace('(pause)',''))
EXTRA={('EP1','track_en','EP1R-12-18d'):("How did scientists even figure out how fast a T. rex was? In the 1970s, British zoologist Alexander said:","How did scientists even figure out how fast a T. rex was? In the 1970s, British zoologist Alexander")}
today=datetime.date.today().isoformat()
for ep in ('EP1','EP2'):
    path=f'{F}/{ep}/收回/{ep}_外語稿.csv'; R=rd(path); orig=[dict(r) for r in R]
    changes=[]; cells=[]; stat={'＝en':0,'舊音軌稿':0,'新寫':0}
    for L,c in (('en','track_en'),('ja','track_ja'),('de','track_de')):
        vs=sorted(glob.glob(f'{W}/{ep}_{c}_v*.csv'), key=lambda p:int(re.search(r'_v(\d+)',p).group(1)))
        V={int(v['lid']):v for v in rd(vs[-1])}
        for i,r in enumerate(R,1):
            cid,idx=r['id'].split('#'); new=V[i]['text']
            if r[c]=='':
                assert new==D[cid][L][int(idx)-1]
                r[c]=new; src=D[cid][L+'_src']
                if cid not in cells: cells.append(cid)
                if c=='track_en': stat['＝en' if src.startswith('＝en') else '舊音軌稿' if src.startswith('舊音軌稿') else '新寫']+=1
                old=r[c+'_舊稿'] if idx=='1' else '（整格舊稿見 #1）'
                changes.append(dict(語言=LANGN[c],id=r['id'],舊=old,新=new,理由=f'中文有改、整格重配，照新預算（≤90%）補寫；來源：{src}'))
            elif (ep,c,cid) in EXTRA:
                assert r[c]==EXTRA[(ep,c,cid)][0]; r[c]=new
                changes.append(dict(語言=LANGN[c],id=r['id'],舊=EXTRA[(ep,c,cid)][0],新=new,理由='接句修正：下一格 ce76e78 以「noticed something:」接上，去掉句尾 said:（這格已交付過，請一併重配）'))
            else:
                assert r[c]==new,(ep,c,r['id'])
    # 其他欄一字不差
    for a,b in zip(orig,R):
        for k in a:
            if k not in ('track_en','track_ja','track_de'): assert a[k]==b[k]
    with open(path,'w',encoding='utf-8-sig',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=list(R[0].keys())); w.writeheader(); w.writerows(R)
    # 改動清單：附加
    cp=f'{F}/{ep}/收回/{ep}_改動清單.csv'; ch=rd(cp)
    ch=[x for x in ch if not x['理由'].startswith('中文有改、整格重配') and not x['理由'].startswith('接句修正')]+changes
    with open(cp,'w',encoding='utf-8-sig',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=['語言','id','舊','新','理由']); w.writeheader(); w.writerows(ch)
    # 報告：補一段
    rp=f'{F}/{ep}/收回/{ep}_報告.md'; txt=open(rp,encoding='utf-8').read()
    txt=txt.split(f'\n## 補 27 格音軌')[0].rstrip('\n')+'\n'
    txt=txt.replace('留空，等新預算再補（en 和三種字幕已填）。','已於 '+today+' 照新預算補上（見下方「補 27 格音軌」）。')
    Lr=[f'\n## 補 27 格音軌（{today}，本集 {len(cells)} 格）','',
        '- 預算：`27格_新預算.csv`，每格合計壓在上限的 90% 以內（英文算字數、日文德文算字元，含標點，不含 (pause)）。',
        f'- track_en 來源：直接用 en 一字不差 {stat["＝en"]} 列（可共用配音）；沿用舊音軌稿（中文意思沒變、放得進）{stat["舊音軌稿"]} 列；新寫或改寫 {stat["新寫"]} 列。',
        '- track_ja／track_de：舊音軌稿放得進且中文意思沒變的照舊，其餘照字幕濃縮或新寫；多列的格照中文句子拆列。',
        '- 檢查：格數、(pause) 數量、≤90% 預算全過；三欄各自重跑去 AI 腔檢查（超額度 0、集內重複 0、跨集 0、句首連接詞 ≤10%）全 PASS；英、日、德母語審稿各一輪，意見已套用（英 4、日 4、德 7 條）。',
        '- 日文讀音：「一匹」「一本」「博士（EP1）」照既定政策保留寫法（いっぴき／いっぽん／はかせ 為一般讀法，EP1 博士 Whisper 實測通過）；EP2 用「はかせ」。',
        '- 改動清單：這 27 格的音軌列在 `'+ep+'_改動清單.csv` 末尾，理由開頭「中文有改、整格重配」；舊稿欄放整格舊音軌（第 #1 列）。',
        '', '| 格 | track_en 字數/上限 | track_ja 字元/上限 | track_de 字元/上限 |', '|---|---|---|---|']
    for cid in cells:
        b=B[cid]; e=sum(nw(t) for t in D[cid]['en']); j=sum(nc(t) for t in D[cid]['ja']); d=sum(nc(t) for t in D[cid]['de'])
        Lr.append(f'| {cid} | {e}/{int(b["英文字數上限"])*0.9:.0f} | {j}/{int(b["日文字數上限"])*0.9:.0f} | {d}/{int(b["德文字元上限"])*0.9:.0f} |')
    if ep=='EP1': Lr+=['','- 另改 1 處已交付的列：EP1R-12-18d track_en 句尾「said:」去掉，否則接不上 ce76e78 的「noticed something:」。這格要一併重配。']
    Lr+=['','- Codex 審查：這批補稿和之前的改動一起送（仍待使用者放行）。']
    open(rp,'w',encoding='utf-8').write(txt+'\n'.join(Lr)+'\n')
    print(ep,'filled cells',len(cells),'changes',len(changes),stat)
