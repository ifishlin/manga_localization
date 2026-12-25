import json,re
new=json.load(open('/private/tmp/claude-501/s/144943756547/scratchpad/langs/_ep1_en_new.json'))
new={int(k):v for k,v in new.items()}
new[105]="It stands far off, panting, watching you. That look on its face? Seems a little hurt."
new[108]="A bone's strength, though, depends only on its thickness, so your bones would only get four times stronger. Each bone carries twice the load."
src=open('/private/tmp/claude-501/s/144943756547/scratchpad/langs/EP1_track_en_prompt1.txt',encoding='utf-8').read()
orig={int(m.group(1)):m.group(2).strip() for m in re.finditer(r'^(\d+)｜(.*)$',src,re.M)}
for k,v in new.items():
    assert len(v)<=len(orig[k]),(k,len(orig[k]),len(v))
    assert orig[k].count('(pause)')==v.count('(pause)'),k
cat={
1:'節奏',2:'節奏',3:'節奏',10:'節奏',14:'節奏',21:'節奏',24:'節奏',26:'節奏',27:'節奏',28:'節奏',29:'節奏',41:'節奏',42:'節奏',43:'節奏',44:'節奏',45:'節奏',47:'節奏',49:'節奏',53:'節奏',66:'節奏',67:'節奏',68:'節奏',69:'用字',72:'頻率',74:'節奏',76:'節奏',77:'節奏',79:'節奏',81:'節奏',84:'頻率',85:'節奏',86:'節奏',100:'節奏',105:'節奏',107:'用字',108:'節奏',111:'節奏',112:'節奏',115:'節奏',116:'節奏',118:'節奏',121:'節奏',123:'節奏',128:'節奏',129:'節奏',132:'用字',141:'節奏',150:'節奏',152:'節奏',159:'節奏',160:'用字',164:'節奏',166:'節奏',174:'節奏',175:'節奏',176:'節奏',177:'節奏',186:'節奏',191:'節奏',193:'頻率',194:'節奏',196:'節奏',202:'節奏',203:'節奏',205:'節奏'}
trace="""72 | right now（本集第 3 次，quota 2） | B
84 | And right now（本集第 4 次，quota 2） | B
1 | 句首 And（場景描述用連接詞串） | A
2 | 句首 And | A
3 | 句首 But | A
10 | (pause) 後句首 And | A
14 | 句首 Actually ／ And | A
21 | 句首 But | A
24 | 句首 So | A
26 | 句首 And（And T. rex comes last） | A
27 | 句首 Then | A
28 | 句首 But | A
29 | (pause) 後句首 And | A
41 | 句首 And | A
42 | 句首 And in the end | A
43 | 句首 Then | A
44 | (pause) 後句首 Then | A
45 | 句首 But | A
47 | 句首 And | A
49 | 句首 And | A
53 | 句首 But | A
66 | 句首 But | A
67 | 句首 But by now | A
68 | 句首 And the weather? | A
69 | 句首 And + 否定對比 not just dinosaurs | C
76 | 句首 Then ／ And | A
77 | (pause) 後句首 But | A
79 | 句首 And you? | A
81 | 句首 So | A
85 | 句首 So | A
86 | 句首 But | A
100 | 句首 But | A
107 | 否定對比 You wouldn't just get taller. You'd get... | C
108 | 句首 But | A
111 | 句首 But | A
112／116 | 連續「So how...」提問（96、112、116 三次） | A
121 | 句首 Then in 2020 | A
132 | 替觀眾講情緒 Then suddenly, your smile freezes | C
160 | 句首 And + 否定對比 it's not speed that saves them | C
193 | thrilled（第 20 行已用 He's thrilled） | B"""
lines=[]
lines.append("發現的痕跡")
lines.append(trace)
lines.append("")
lines.append("改稿")
for k in sorted(new):
    lines.append(f"{k} | {new[k]} | {cat[k]}")
lines.append("")
lines.append("備註：109、163 的句首 So 是博士教學的結論句，185 的 Then 是回想動作的時間接點，190 的 Then 是隧道開關的順序；想不到更順又不加長的改法，留原句。")
lines.append(f"改了 {len(new)} 行")
open('/private/tmp/claude-501/s/144943756547/scratchpad/langs/EP1_track_en_reply1.txt','w',encoding='utf-8').write("\n".join(lines)+"\n")
print(len(new))
