import re
src=open('/private/tmp/claude-501/s/144943756547/scratchpad/langs/EP1_track_en_prompt1.txt',encoding='utf-8').read()
orig={}
for m in re.finditer(r'^(\d+)｜(.*)$',src,re.M):
    orig[int(m.group(1))]=m.group(2).strip()
new={
1:"You're running through nothing but mud, between trees three stories tall.",
2:"Never in your life have you run this fast.",
3:"The thing behind you is faster still.",
10:"(pause) The one person who still cares about you? The department admin.",
14:"This isn't your first job for the Doc. He said he'd pay last time, too. (pause)",
21:"You stay glued to your phone. You don't even look up.",
24:"The Doc draws you a long timeline on the board.",
26:"After that, the Cretaceous, up to 66 million years ago. T. rex shows up last.",
27:"Class is in session. Lesson one: The bigger the animal, the slower it runs. He's holding a big dinosaur in one hand and a little one in the other. The big one is twice as tall as the little one.",
28:"Its legs only get four times stronger, while it's eight times heavier. Legs that can't hold it up can't run fast.",
29:"(pause) You? Still scrolling on your phone.",
41:"He hands you a survival guide, too. Thick and heavy.",
42:"You look at the guide. Then at the bag of chips next to it. The chips win.",
43:"Into the backpack they go, along with the button.",
44:"The Doc says he'll pull the lever once you're ready. (pause) He pulls it anyway.",
45:"Nothing happens, so the Doc gives it a good, hard smack.",
47:"Back then, a huge sea ran down its middle, and you land in the western half.",
49:"You land face-first. Behind you, the tunnel closes right after.",
53:"You look for some grass to sit on. In this era, though, grass hasn't spread into meadows yet. All you see are ferns, waist-high.",
66:"Those mountains to the west are the Rockies, still young, only just starting their slow rise.",
67:"Now look east. There used to be a huge sea that split North America into an eastern half and a western half. By now it's mostly drained away, and all that's left is a shallow bay reaching up from the south.",
68:"The weather? Warm and humid, averaging 52 to 54 degrees Fahrenheit year-round, a bit warmer than Montana today. Most trees are short flowering ones: palms, magnolias, and other broadleaf trees. Ferns cover the ground, dawn redwoods line the river, plus cycads and ginkgoes.",
69:"Dinosaurs aren't the only ones here. There are crocodiles, turtles, and fish in the river, lizards and snakes in the undergrowth, birds in the trees, and tiny mammals scurrying around on the ground. (pause)",
72:"This very spot you're standing on... (pause) is T. rex's hometown.",
74:"The mud around its edges is still oozing water.",
76:"Across the river, the Edmontosaurus all lift their heads at once and stop drinking. They're all looking behind you.",
77:"You don't want to turn around. (pause) You do anyway.",
79:"It's as tall as a giraffe and as heavy as an elephant: about nine tons. One bite can crunch right through a Triceratops bone. You? Barely up to its knee.",
81:"Tip one: hide. Into the ferns you dive, but your butt's still sticking out.",
84:"It's staring you dead in the eye.",
85:"Tip three: climb a tree. Up the nearest one you go. (pause)",
86:"This tree's a lot bendier than you thought.",
100:"Mid-chase, though, it starts to slow down. A body that heavy can't run. The moment its legs try, the bones give out.",
105:"It stands far off, panting, watching you. That look on its face? It seems a little hurt.",
107:"Say we made you twice as tall. You'd also get wider and thicker, so you'd end up eight times heavier.",
108:"A bone's strength, though, depends only on its thickness, so your bones would only get four times stronger. Every bone carries twice the load.",
111:"Even all that muscle doesn't help. Past a power walk, its leg bones break. (pause)",
112:"How fast can a T. rex really run, then? In 2017, German scientist Hirt worked out animals' top speeds from weight alone.",
115:"Body shape matters too, of course. At the same weight, a person and a cheetah? Not even close. (pause)",
116:"How did scientists even figure out how fast a T. rex was? In the 1970s, a British zoologist named Alexander,",
118:"Measure how high a dinosaur's butt is and how long its stride is, and you can estimate its speed. It's like a pendulum: once you know how long it is, you know how fast it swings.",
121:"Come 2020, another team combined several of these methods with newly dug-up fossils and estimated speeds for over 70 kinds of dinosaurs at once. It turned out some dinosaurs had long legs for walking long distances without tiring.",
123:"Not everyone agrees, though. Some have calculated that a T. rex might hit over 20 miles an hour, about as fast as a bike.",
128:"You crouch by the river and finally get a drink. (pause) You look up when you're done, and there's no cover out here at all. You're like the last piece of fried chicken on the buffet table. (pause)",
129:"You duck into the woods instead. At least those look a little less like a restaurant.",
132:"The smile dies on your face.",
141:"You throw the stun gun at it instead, and nail it right in the head. (pause)",
150:"Suddenly, all three take off, running in different directions. (pause)",
152:"In the shadows, glowing yellow eyes. A 14-year-old T. rex, a teenager. Not bulked up yet, only about 2,000 pounds, but it can hit about 33 miles an hour. Grown-up T. rexes eat Triceratops. A teenage T. rex? Its favorite food is anything your size.",
159:"Impalas and zebras still got away two out of every three times.",
160:"What saves them isn't speed. Impalas can run super fast, but when chased, they actually don't go full speed.",
164:"Move one: while it's still far off, zigzag left and right. No stopping, no slowing down. Get some distance first.",
166:"It's going too fast to stop, so it has to swing around in a big loop. That leaves you a step or two ahead.",
174:"This time, it wipes out. Hard. (pause)",
175:"It bounces right back up.",
176:"Humans are born distance runners, after all. Just hold out longer. (pause) Problem is, you haven't even passed PE.",
177:"You're spent, though. You just want to hide somewhere.",
186:"It takes a bite. (pause) That's the first bag of chips on Earth in 66 million years.",
191:"Your backpack, though, is still sitting on the ground, with your wallet and student ID inside.",
193:"You hand the tooth and the photo to the Doc, and he's over the moon.",
194:"Until he turns the camera over and takes a look.",
196:"Out comes the cash from the envelope, and in goes a receipt.",
202:"On your desk: yet another bill.",
203:"At least your phone's fully charged.",
205:"What if, this time, you run into the one that wiped out the dinosaurs?",
}
bad=0
for k,v in new.items():
    o=orig[k]
    if len(v)>len(o): print("TOO LONG",k,len(o),len(v)); bad+=1
    if o.count('(pause)')!=v.count('(pause)'): print("PAUSE",k); bad+=1
    if '—' in v or ' - ' in v or '–' in v: print("DASH",k); bad+=1
    for p in ['which means','that means','in other words','turns out','of course','sure enough','just like that','right now','every single','no choice but']:
        if p in v.lower() and p not in o.lower(): print("BLACK",k,p)
print("edits",len(new),"bad",bad)
# right now count
full={**orig,**new}
print("right now:",sum(len(re.findall(r'\b[Rr]ight now\b',t)) for t in full.values()))
# sentence-initial connectives estimate
conn=re.compile(r'^(And|But|So|Then|Now|Also|Actually|Well|Okay|Oh|Hey|Still|Anyway|Plus)\b')
cnt=0;tot=0;flag=[]
for k in sorted(full):
    t=full[k].replace('(pause)','').strip()
    for s in re.split(r'(?<=[.!?])\s+',t):
        s=s.strip()
        if not s: continue
        tot+=1
        if conn.match(s): cnt+=1; flag.append(k)
print("conn",cnt,"/",tot,round(cnt/tot*100,1),sorted(set(flag)))
import json
json.dump(new,open('/private/tmp/claude-501/s/144943756547/scratchpad/langs/_ep1_en_new.json','w'),ensure_ascii=False,indent=0)
