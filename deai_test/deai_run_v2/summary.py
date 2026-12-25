import csv, json, glob, sys, datetime, importlib.util, pathlib
T='/Users/fish/.claude/skills/narration-localization/tools/deai_check.py'
spec=importlib.util.spec_from_file_location('dc',T); dc=importlib.util.module_from_spec(spec); spec.loader.exec_module(dc)
D='/private/tmp/claude-501/s/144943756547/scratchpad/deai/run3'
rows=[]; cats={}
for e in range(1,6):
    ep=f'EP{e}'
    b=json.load(open(f'{D}/{ep}_check1.json',encoding='utf-8'))
    last=sorted(glob.glob(f'{D}/{ep}_check*.json'),key=lambda p:int(p.split('check')[1].split('.')[0]))[-1]
    f=json.load(open(last,encoding='utf-8'))
    ch={}
    for p in sorted(glob.glob(f'{D}/{ep}_changes*.csv')):
        for r in csv.DictReader(open(p,encoding='utf-8')):
            if r['lid'] in ch: ch[r['lid']]['new']=r['new']; ch[r['lid']]['reason']+='；'+r['reason']
            else: ch[r['lid']]=dict(r)
    ch={k:v for k,v in ch.items() if v['old']!=v['new']}
    seen={}
    for lid in sorted(ch,key=int):
        c=ch[lid]
        if c['old'] in seen: c['reason']=f'同句回放行，跟著 {seen[c["old"]]} 改'
        else: seen[c['old']]=lid
    cnt={c:0 for c in dc.CATS}
    for c in ch.values(): cnt[dc.classify(c['reason'])]+=1
    S0,S1=b['summary'],f['summary']
    e_hits=lambda j: sum(c['total'] for c in j.get('tic_counts',[]) if c['cat']=='E')
    ab=lambda j: sum(c['total'] for c in j.get('tic_counts',[]) if c['cat'] in ('A','B'))
    cross=b.get('cross',[])
    rows.append((ep,S0,S1,e_hits(b),e_hits(f),ab(b),ab(f),cnt,cross,len(ch)-cnt['回放']))
    cats[ep]=cnt
L=[f'# EP1～EP5 中文旁白去 AI 腔 總表（{datetime.date.today()}，v2：含 E 類句型與通順審稿）','',
   '做法：依 EP1→EP5 順序，每集「檢查→編輯子代理→程式核對→通順審稿子代理→再檢查→登記資料庫→報告」。後做的集避開先做的兩集。每集的逐行報告在同資料夾 `EPx_zh_20261225_v2.md`，改動清單在 `../changes/EPx_zh_20261225_v2.csv`。','',
   '## 1. 改前 → 改後','',
   '| 集 | 句數 | 必改行（超額度＋跨集） | AI 句型 E 命中行 | 口頭禪 A/B 命中行 | 集內重複片段 | 跨集撞到 | 結果 |','|---|---|---|---|---|---|---|---|']
for ep,S0,S1,e0,e1,a0,a1,cnt,cross,n in rows:
    L.append(f"| {ep} | {S0['lines']} | {S0['tic_over']+S0['cross']} → {S1['tic_over']+S1['cross']} | {e0} → {e1} | {a0} → {a1} | {S0['repeat_over']} → {S1['repeat_over']} | {S0['cross']} → {S1['cross']} | {'PASS' if S1['pass'] else 'FAIL'} |")
L+=['','## 2. 改了幾句、為什麼（不含回放行）','','| 集 | 用字（AI 句型／機器字） | 頻率（口頭禪超額度、集內重複、跨集） | 節奏 | 通順 | 合計 | 另有回放行 |','|---|---|---|---|---|---|---|']
tot={c:0 for c in dc.CATS}
for ep,S0,S1,e0,e1,a0,a1,cnt,cross,n in rows:
    L.append(f"| {ep} | {cnt['用字']} | {cnt['頻率']} | {cnt['節奏']} | {cnt['通順']} | {n} | {cnt['回放']} |")
    for c in dc.CATS: tot[c]+=cnt[c]
L.append(f"| 合計 | {tot['用字']} | {tot['頻率']} | {tot['節奏']} | {tot['通順']} | {sum(tot.values())-tot['回放']} | {tot['回放']} |")
L+=['','## 3. 資料庫（跨集）實際擋到的','']
for ep,S0,S1,e0,e1,a0,a1,cnt,cross,n in rows:
    rec=', '.join(S0.get('recent_eps') or []) or '無'
    if cross:
        for x in cross: L.append(f"- {ep}（比對 {rec}）：「{x[0]}」行 {', '.join(map(str,x[1]))}，{', '.join(x[2])} 用過 → 改掉")
    else: L.append(f"- {ep}（比對 {rec}）：0 句")
out=pathlib.Path(sys.argv[1]); tail=''
if out.exists():
    t=out.read_text(encoding='utf-8'); k=t.find('\n## 4.')
    if k>=0: tail=t[k:]
out.write_text('\n'.join(L)+'\n'+tail,encoding='utf-8'); print('\n'.join(L))
