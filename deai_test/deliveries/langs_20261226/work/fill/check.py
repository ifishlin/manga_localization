import csv, sys, re, importlib
sys.path.insert(0, '.'); import drafts; importlib.reload(drafts); D = drafts.D
rd=lambda p: list(csv.DictReader(open(p,encoding='utf-8-sig',newline='')))
B={r['cid']:r for r in rd('/Volumes/Fish/personal/fit_en_work/langs/27格_新預算.csv')}
def nw(t): return len(t.replace('(pause)','').split())
def nc(t): return len(t.replace('(pause) ','').replace('(pause)',''))
F='/Volumes/Fish/personal/fit_en_work/langs'
rows={ep: rd(f'{F}/{ep}/收回/{ep}_外語稿.csv') for ep in ('EP1','EP2')}
prob=0
for ep in ('EP1','EP2'):
    R=rows[ep]
    for i,r in enumerate(R):
        if r['track_en']!='' or r['id'].split('#')[1]!='1': continue
        cid=r['id'].split('#')[0]; cell=[x for x in R if x['id'].split('#')[0]==cid]
        d=D[cid]; b=B[cid]
        lim={'en':int(b['英文字數上限'])*0.9,'ja':int(b['日文字數上限'])*0.9,'de':int(b['德文字元上限'])*0.9}
        for L in ('en','ja','de'):
            txt=d[L]
            if len(txt)!=len(cell): print('列數不符',cid,L); prob+=1
            n=sum((nw if L=='en' else nc)(t) for t in txt)
            flag='' if n<=lim[L] else ' ✗超'
            if flag: prob+=1
            for t,c in zip(txt,cell):
                if t.count('(pause)')!=c['中文'].count('（停）'): print('停不符',cid,L,t); prob+=1
                if re.search('[—–…„“”]',t): print('符號',cid,L,t); prob+=1
                if L=='en' and t==c['en']: pass
            print(f"{cid:13s} {L} {n:4d}/{lim[L]:5.1f}{flag}  [{d[L+'_src']}]")
        # 鄰格接句
        prv=R[i-1] if i>0 else None; nxt=R[i+len(cell)] if i+len(cell)<len(R) else None
        for L,col in (('en','track_en'),('ja','track_ja'),('de','track_de')):
            if prv and not re.search(r'[.!?。！？)]\s*$', prv[col]): print('   ← 前格未收句', L, repr(prv[col][-30:]))
            if nxt and not re.search(r'[.!?。！？)]\s*$', d[L][-1]): print('   → 本格末未收句', L, repr(d[L][-1][-30:]), '| 後格:', repr(nxt[col][:30]))
print('problems', prob)
