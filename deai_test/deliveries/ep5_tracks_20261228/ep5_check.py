#!/usr/bin/env python3
"""用法: python3 ep5_check.py <en|ja|de> <draft.py>   draft.py 裡要有 D = {id: text}（可有 N = {id: note}）"""
import csv,sys,re,importlib.util
lang,draft=sys.argv[1],sys.argv[2]
col={'en':'en字元上限','ja':'ja字數上限','de':'de字元上限'}[lang]
rows=list(csv.DictReader(open(__file__.rsplit('/',1)[0]+'/送出.csv',encoding='utf-8-sig')))
spec=importlib.util.spec_from_file_location('d',draft); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D=m.D; LIM=getattr(m,'LIM',{})  # 實測後放寬的上限 {id: chars}
def n(t): return len(t.replace('(pause) ','').replace('(pause)',''))
probs=[];tot=0;over90=0
for r in rows:
    i=r['id']; lim=LIM.get(r['id'],int(r[col])); est=r['估的']=='是'
    if i not in D: probs.append((i,'缺')); continue
    t=D[i].strip(); tot+=1
    zp=r['中文'].count('（停）'); tp=t.count('(pause)')
    if zp!=tp: probs.append((i,f'(pause) {tp}≠{zp}'))
    if r['中文'].rstrip().endswith('（停）') and not t.rstrip().endswith('(pause)'): probs.append((i,'(pause) 不在句尾'))
    L=n(t); cap=0.85 if est else 0.9
    if L>lim: probs.append((i,f'超過上限 {L}>{lim}'))
    elif L>lim*cap: over90+=1; probs.append((i,f'超 {int(cap*100)}% {L}/{lim}'))
    if re.search(r'[—–]|(?<=\w)-(?=\w)',t) and lang!='en': probs.append((i,'連字號/破折號'))
    if '—' in t or '–' in t: probs.append((i,'破折號'))
    if lang=='de' and re.search(r'[„“”]',t): probs.append((i,'德文引號'))
    if lang=='de' and re.search(r'\b(km|km/h|%|°C|z\.B\.|usw\.|ca\.|Dr\.)',t): probs.append((i,'縮寫'))
    if lang=='de' and re.search(r'\bSie\b|\bIhnen\b|\bIhr\b',t): probs.append((i,'Sie?'))
    if lang=='ja' and re.search(r'博士',t): probs.append((i,'博士→はかせ'))
    if lang=='ja' and re.search(r'[、，]\s*[0-9一二三四五六七八九十]',t) and re.search(r'[一二三]、[一二三]',t): probs.append((i,'頓號夾數字'))
    if lang=='en' and re.search(r'\b(crucial|delve|showcase|vibrant|testament|pivotal|robust|landscape)\b',t,re.I): probs.append((i,'AI 字'))
extra=[k for k in D if k not in {r['id'] for r in rows}]
if extra: probs.append(('多餘',extra))
print(f'{lang}: {tot}/{len(rows)} 行, problems {len(probs)}')
for p in probs: print(' ',p)
