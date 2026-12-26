"""把補稿填進各欄最新 v 檔 → 新 v 檔（lid 不變），順便改 EP1 track_en 12-18d 接句。用法：python3 build_v.py"""
import csv, sys, glob, re, importlib
sys.path.insert(0,'.'); import drafts; D=drafts.D
rd=lambda p: list(csv.DictReader(open(p,encoding='utf-8-sig',newline='')))
W='/private/tmp/claude-501/s/144943756547/scratchpad/langs'
F='/Volumes/Fish/personal/fit_en_work/langs'
EXTRA={('EP1','track_en','EP1R-12-18d'):("How did scientists even figure out how fast a T. rex was? In the 1970s, British zoologist Alexander said:","How did scientists even figure out how fast a T. rex was? In the 1970s, British zoologist Alexander")}
for ep in ('EP1','EP2'):
    R=rd(f'{F}/{ep}/收回/{ep}_外語稿.csv')
    for L,c in (('en','track_en'),('ja','track_ja'),('de','track_de')):
        vs=sorted(glob.glob(f'{W}/{ep}_{c}_v*.csv'), key=lambda p:int(re.search(r'_v(\d+)',p).group(1)))
        V0=rd(vs[-1]); n=int(re.search(r'_v(\d+)',vs[-1]).group(1))
        byl={int(v['lid']):v for v in V0}; V=[]; cnt=0
        for i,r in enumerate(R,1):
            cid,idx=r['id'].split('#'); idx=int(idx)
            if r[c]=='':
                V.append(dict(ep=ep,cid=cid,idx=str(idx),lid=str(i),text=D[cid][L][idx-1])); cnt+=1; continue
            v=byl[i]; assert v['cid']==cid and int(v['idx'])==idx and v['text']==r[c], (ep,c,r['id'])
            k=(ep,c,cid)
            if k in EXTRA:
                assert v['text']==EXTRA[k][0]; v=dict(v); v['text']=EXTRA[k][1]
            V.append(v)
        out=f'{W}/{ep}_{c}_v{n+1}.csv'
        with open(out,'w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=V[0].keys()); w.writeheader(); w.writerows(V)
        print(out, 'filled', cnt)
