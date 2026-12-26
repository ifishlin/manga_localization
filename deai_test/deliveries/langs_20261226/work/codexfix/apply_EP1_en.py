"""套用 Codex EP1 en 審查結論：改 v 檔（新版號）＋ 收回檔 ＋ 改動清單 ＋ 補充改動清單。"""
import csv, glob, re, datetime, sys
rd=lambda p: list(csv.DictReader(open(p,encoding='utf-8-sig',newline='')))
W='/private/tmp/claude-501/s/144943756547/scratchpad/langs'
F='/Volumes/Fish/personal/fit_en_work/langs/EP1/收回'
LANGN={'en':'正式英文配音稿','track_en':'國際版英文音軌'}
TAG='Codex 定稿審查 2026-12-26'
# (col, id, new, 類型, 理由)
E=[
('track_en','EP1R-02-N03#2',"(pause) The person who cares about you most now? The department admin.",'WRONG','「the one person who still cares」變成只剩一個人關心；中文是「最關心你的人」'),
('track_en','EP1R-04-N05#1',"The Doc starts class. Lesson one: The bigger the animal, the slower it runs. He's holding a big dinosaur in one hand and a little one in the other. The big one is twice as tall as the little one.",'LOSS','「Class is in session」漏掉「博士開始上課」；改後與 en 一字不差，可共用配音'),
('track_en','c47d2a5#1',"Its legs only get four times stronger, but it's eight times heavier. If its legs can't support it, it can't run fast.",'UNNATURAL','「Legs that can’t hold it up can’t run fast」把腿當跑的主體，母語覺得彆扭'),
('en','EP1R-04-N18#2',"You stuff it into your backpack, along with the button.",'WRONG','中文「它」是單數（指南），英文用了複數 them'),
('track_en','EP1R-04-N18#2',"Into the backpack it goes, along with the button.",'WRONG','中文「它」是單數（指南），英文用了複數 they'),
('track_en','EP1R-04-17f#1',"The Doc says he'll pull the lever once you're ready. (pause) He pulls it right away.",'LOSS','「anyway」漏掉「直接就拉了」的「馬上」'),
('track_en','EP1R-05-01d#2',"Back then, a huge sea ran down its middle. You land in the western half.",'UNNATURAL','一句裡過去式接現在式（ran…, and you land）不順，拆成兩句'),
('track_en','EP1R-06-05d#1',"You look for grass to sit and rest on. In this era, though, grass hasn't spread into meadows yet. All you see are ferns, waist-high.",'LOSS','漏掉「休息」'),
('track_en','EP1R-08-05d#1',"The weather? Warm and humid, averaging 52 to 54 degrees Fahrenheit for the year, a bit warmer than Montana today. Most trees are short flowering ones: palms, magnolias, and other broadleaf trees. Ferns cover the ground, dawn redwoods line the river, plus cycads and ginkgoes.",'WRONG','「year-round」像整年都這個溫度；中文是「一年平均」（en 原本就是 over the year，不用改）'),
('en','EP1R-09-01#1',"You look down. Right next to your shoe, there's a footprint. Three toes, and it's about as long as your leg.",'WRONG','「An inch from your shoe」多出中文沒有的距離'),
('track_en','EP1R-09-08#1',"Tip one: hide. You dive into the ferns, but your butt's still sticking out.",'UNNATURAL','「Into the ferns you dive」太文藝；改後與 en 一字不差'),
('en','c74f09a#1',"Now it's staring you dead in the eye.",'WRONG','「See for yourself」多出中文沒有的指令，也丟了「現在」（不用 Right now：本集已達口頭禪額度）'),
('track_en','EP1R-11-02#1',"Mid-chase, though, it starts to slow down. A body that heavy can't run. The moment it tries, its leg bones give out.",'UNNATURAL','「The moment its legs try」把腿當主體，改成牠一跑腿骨就撐不住'),
('en','ce76e78#1',"noticed something: from a ferret to a rhino, every animal's speed follows the same rule. It comes down to how long its legs are and how far each stride goes.",'UNNATURAL','「how fast an animal runs follows」動詞堆疊不順'),
('track_en','ce76e78#1',"noticed something: from a ferret to a rhino, every animal's speed follows the same rule: leg length and stride length.",'UNNATURAL','「how fast an animal runs follows」動詞堆疊不順'),
('track_en','EP1R-12-25d#1',"People are still arguing about this, though. Some have calculated that a T. rex might hit over 20 miles an hour, about as fast as a bike.",'LOSS','「Not everyone agrees」比中文「還在吵」弱'),
('en','EP1R-12-26d#1',"Whichever answer is right, one thing's for sure: a T. rex is slow to speed up, and even slower to turn. If you're a decent runner, you've got a real shot at turning as you run and leaving it behind.",'UNNATURAL','「cutting away hard」意思不清；中文是「邊跑邊轉彎」'),
('track_en','c0a31e6#1',"You duck into the woods. At least in there, it looks a little less like a restaurant.",'UNNATURAL','「At least those look」指代不清'),
('track_en','EP1R-16-10d#1',"Humans are born distance runners, after all. Just hold out longer. (pause) Problem is, you haven't even finished PE.",'WRONG','「haven’t passed PE」是沒及格；中文是「學分還沒修完」'),
('track_en','EP1R-18-N02#1',"The Doc turns the camera over and takes a look.",'WRONG','「Until」加了中文沒有的轉折；中文只是「接著」。改後與 en 一字不差'),
('track_en','EP1R-09-15#1',"Its jaws snap shut on air. Not because you're quick. Pure luck: your hands, which only ever type, had already given out.",'UNNATURAL','「hands that only ever type」沒接到「你」；加 your'),
('track_en','EP1R-11-05d#1',"A blurry shot, but that's clearly a T. rex. (pause) Mission half done. Now the tooth.",'UNNATURAL','「Photo’s a bit blurry, but clearly a T. rex」像在說照片是暴龍'),
]
R=rd(f'{F}/EP1_外語稿.csv'); byid={r['id']:r for r in R}
changes=[]
for col in ('en','track_en'):
    vs=sorted(glob.glob(f'{W}/EP1_{col}_v*.csv'), key=lambda p:int(re.search(r'_v(\d+)',p).group(1)))
    V=rd(vs[-1]); n=int(re.search(r'_v(\d+)',vs[-1]).group(1))
    idmap={f"{v['cid']}#{v['idx']}":v for v in V}
    for c,i,new,typ,why in E:
        if c!=col: continue
        r=byid[i]; v=idmap[i]
        assert r[col]==v['text'],(i,r[col],v['text'])
        assert r[col]!=new,i
        old=r[col]; r[col]=new; v['text']=new
        changes.append(dict(語言=LANGN[col],id=i,舊=old,新=new,理由=f'{TAG}（{typ}）：{why}'))
    out=f'{W}/EP1_{col}_v{n+1}.csv'
    with open(out,'w',encoding='utf-8',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=['ep','cid','idx','lid','text']); w.writeheader(); w.writerows(V)
    print('wrote',out,len(V))
with open(f'{F}/EP1_外語稿.csv','w',encoding='utf-8-sig',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(R[0].keys())); w.writeheader(); w.writerows(R)
cp=f'{F}/EP1_改動清單.csv'; ch=[x for x in rd(cp) if not x['理由'].startswith(TAG)]+changes
for p in (cp,f'{F}/EP1_補充改動清單_codex.csv'):
    with open(p,'w',encoding='utf-8-sig',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=['語言','id','舊','新','理由']); w.writeheader(); w.writerows(ch if p==cp else changes)
print('changes',len(changes), 'en',sum(1 for c in changes if c['語言']=='正式英文配音稿'),'track_en',sum(1 for c in changes if c['語言']=='國際版英文音軌'))
