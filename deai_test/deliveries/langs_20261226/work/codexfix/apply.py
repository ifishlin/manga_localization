"""通用：套用 Codex 審查結論。用法 python3 codexfix/apply.py EP1 ja  （讀 codexfix/edits_EP1_ja.py 的 E）
改 v 檔（新版號）＋ 收回檔 ＋ 改動清單 ＋ EPx_補充改動清單_codex_<lang>.csv；並檢查 (pause) 數、27 格預算、音軌不變長。"""
import csv, glob, re, sys, importlib
ep,lang=sys.argv[1],sys.argv[2]
sys.path.insert(0,'codexfix'); E=importlib.import_module(f'edits_{ep}_{lang}').E
rd=lambda p: list(csv.DictReader(open(p,encoding='utf-8-sig',newline='')))
W='/private/tmp/claude-501/s/144943756547/scratchpad/langs'
F=f'/Volumes/Fish/personal/fit_en_work/langs/{ep}/收回'
LANGN={'en':'正式英文配音稿','track_en':'國際版英文音軌','track_ja':'國際版日文音軌','track_de':'國際版德文音軌','sub_ja':'日文字幕','sub_de':'德文字幕','sub_es':'西文字幕'}
TAG='Codex 定稿審查 2026-12-26'
B={r['cid']:r for r in rd('/Volumes/Fish/personal/fit_en_work/langs/27格_新預算.csv')}
nw=lambda t: len(t.replace('(pause)','').split()); nc=lambda t: len(t.replace('(pause) ','').replace('(pause)',''))
R=rd(f'{F}/{ep}_外語稿.csv'); byid={r['id']:r for r in R}
changes=[]; cols=sorted({e[0] for e in E}); problems=0
for col in cols:
    vs=sorted(glob.glob(f'{W}/{ep}_{col}_v*.csv'), key=lambda p:int(re.search(r'_v(\d+)',p).group(1)))
    V=rd(vs[-1]); n=int(re.search(r'_v(\d+)',vs[-1]).group(1)); idmap={f"{v['cid']}#{v['idx']}":v for v in V}
    L={f"{v['cid']}#{v['idx']}":v['text'] for v in rd(f'{W}/{ep}_{col}_lines.csv')}
    for c,i,new,typ,why in E:
        if c!=col: continue
        r=byid[i]; v=idmap[i]
        assert r[col]==v['text'],(i,r[col],v['text']); assert r[col]!=new,i
        old=r[col]; r[col]=new; v['text']=new
        if old.count('(pause)')!=new.count('(pause)'): problems+=1; print('PAUSE MISMATCH',i)
        if col.startswith('track_'):
            cid=i.split('#')[0]
            if cid in B:
                key={'track_en':'英文字數上限','track_ja':'日文字數上限','track_de':'德文字元上限'}[col]; f=nw if col=='track_en' else nc
                tot=sum(f(x['text']) for x in V if x['cid']==cid); lim=int(B[cid][key])*0.9
                if tot>lim: problems+=1; print('OVER BUDGET',cid,tot,lim)
            elif len(new)>len(L[i]): problems+=1; print('LONGER THAN ORIGINAL',i,len(L[i]),len(new))
        changes.append(dict(語言=LANGN[col],id=i,舊=old,新=new,理由=f'{TAG}（{typ}）：{why}'))
    out=f'{W}/{ep}_{col}_v{n+1}.csv'
    with open(out,'w',encoding='utf-8',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=['ep','cid','idx','lid','text']); w.writeheader(); w.writerows(V)
    print('wrote',out)
with open(f'{F}/{ep}_外語稿.csv','w',encoding='utf-8-sig',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(R[0].keys())); w.writeheader(); w.writerows(R)
cp=f'{F}/{ep}_改動清單.csv'; ch=rd(cp)+changes
with open(cp,'w',encoding='utf-8-sig',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=['語言','id','舊','新','理由']); w.writeheader(); w.writerows(ch)
with open(f'{F}/{ep}_補充改動清單_codex_{lang}.csv','w',encoding='utf-8-sig',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=['語言','id','舊','新','理由']); w.writeheader(); w.writerows(changes)
print('changes',len(changes),{c:sum(1 for x in changes if x['語言']==LANGN[c]) for c in cols},'problems',problems)
