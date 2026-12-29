import re, csv, importlib.util
def load(p):
    s=importlib.util.spec_from_file_location("m",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.D
def codex(p):
    r={}
    for line in open(p,encoding='utf-8'):
        parts=[x.strip() for x in line.split('|',3)]
        if len(parts)>=3 and re.match(r'^\d+-\d+$',parts[0]): r[parts[0]]=(parts[1],parts[2])
    return r
# 必配：我逐格判斷的結果（其餘全部可不配）
MUST={
 ('EP5','en','8-10'):'拿不準：舊句說「熔掉鉛管」，畫面畫的是一塊鉛，中文只說熔化鉛；觀眾聽到鉛管、看到鉛塊可能覺得對不上',
 ('EP5','ja','8-02'):'文法錯：「通りを反響した」助詞用錯（反響する不接を），母語者會覺得不對',
 ('EP3','en','8-06'):'跟畫面矛盾：舊句說 the guy，分鏡圖裡拿走石頭的是帕夫洛夫老奶奶',
 ('EP3','de','8-06'):'跟畫面矛盾：舊句 Der Nachbar 是男性，分鏡圖裡拿走石頭的是帕夫洛夫老奶奶',
 ('EP3','ja','18-02'):'拿不準：「半分以上厚い」要表達厚了五成以上，日文這樣講有人會聽成別的意思；數字相關所以保守標必配',
}
CAT={'WRONG':'Codex 標 WRONG，但舊句在上下文裡聽得懂、沒違背中文',
     'LOSS':'舊句少了一點中文的細節，意思沒錯',
     'UNNATURAL':'舊句沒錯，新句只是更順',
     'TTS':'舊句沒錯，新句只是念起來更穩',
     '-':'我自己順稿，舊句沒錯'}
for ep,epl in (('ep3','EP3'),('ep5','EP5')):
    out=f'/Volumes/Fish/personal/fit_en_work/langs/{epl}/{epl}_必配清單.csv'
    rows=[]; stat={}
    for lang in ('en','ja','de'):
        old=load(f'{ep}/old_{epl}_{lang}_draft_precodex.py'); new=load(f'{ep}/{epl}_{lang}_draft.py')
        cx=codex(f'langs/codex_{epl}/{lang}_answer.txt')
        skip={'12-01','15-01','15-03','15-05'} if epl=='EP3' else set()
        n=0;m=0
        for k in new:
            if k not in old or old[k]==new[k] or k in skip: continue
            base=re.sub(r'[a-z]$','',k)
            must=MUST.get((epl,lang,k))
            if must: flag='是'; reason=must; m+=1
            else:
                cat,why=cx.get(k,('-','')) if k==base else ('-','')
                flag='否'; reason=CAT[cat]+('；Codex 說：'+why.rstrip('.') if why and why!='-' else '')
            rows.append([f'track_{lang}',k,flag,reason,old[k],new[k]]); n+=1
        stat[lang]=(n,m)
    with open(out,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(['語言','id','必配','理由','舊','新']); w.writerows(rows)
    print(epl,out,stat,'rows',len(rows))
