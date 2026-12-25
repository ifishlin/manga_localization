#!/bin/bash
# 用法：ep.sh EP1 <stage> [round]
#   s1 r   : check{r} + prompt{r}            （之後派編輯子代理：prompt{r}.txt → reply{r}.txt）
#   s2 r   : parse + verify + fluency-prompt （之後派通順子代理：fprompt{r}.txt → freply{r}.txt）
#   s3 r   : fluency-parse + verify + check{r+1}
#   fin    : ingest + report
set -e
EP=$1; ST=$2; R=${3:-1}
D=/private/tmp/claude-501/s/144943756547/scratchpad/deai/run3
T=$HOME/.claude/skills/narration-localization/tools/deai_check.py
P=$HOME/.claude/skills/narration-localization/prompts
PB=/Volumes/Fish/personal/manga_localization/phrasebook
cd $D
L=${EP}_zh_lines.csv
if [ "$R" = 1 ]; then IN=$L; else IN=${EP}_v$((R-1)).csv; fi
case $ST in
  s1)
    python3 $T check $IN --lang zh --ep $EP --pb $PB -o ${EP}_check$R.md --json ${EP}_check$R.json || true
    python3 $T prompt $IN --lang zh --ep $EP --pb $PB --report ${EP}_check$R.json --template $P/10_deai_editor_pass.md -o ${EP}_prompt$R.txt $NOTE ;;
  s2)
    python3 $T parse ${EP}_reply$R.txt --lines $IN -o ${EP}_edited$R.csv
    python3 $T verify $L ${EP}_edited$R.csv --lang zh -o ${EP}_v$R.csv --changes ${EP}_changes$R.csv --report ${EP}_check$R.json --rejects ${EP}_rejects.csv
    python3 $T fluency-prompt $IN ${EP}_v$R.csv --lang zh --template $P/11_deai_fluency_review.md -o ${EP}_fprompt$R.txt ;;
  s3)
    python3 $T fluency-parse ${EP}_freply$R.txt --lines ${EP}_v$R.csv --orig $IN --reasons ${EP}_edited$R.csv -o ${EP}_edited${R}f.csv
    python3 $T verify $L ${EP}_edited${R}f.csv --lang zh -o ${EP}_v$R.csv --changes ${EP}_changes$R.csv --report ${EP}_check$R.json
    python3 $T check ${EP}_v$R.csv --lang zh --ep $EP --pb $PB -o ${EP}_check$((R+1)).md --json ${EP}_check$((R+1)).json || true ;;
  fin)
    LAST=$(ls ${EP}_v*.csv | sort -V | tail -1); CH=$(ls ${EP}_changes*.csv | sort -V | tr '\n' ' '); FR=$(ls ${EP}_freply*.txt 2>/dev/null | tr '\n' ' ')
    N=$(ls ${EP}_check*.json | sort -V | tail -1)
    python3 $T ingest $LAST --lang zh --ep $EP --pb $PB $DRAFT
    python3 $T report --ep $EP --lang zh --before ${EP}_check1.json --after $N --changes $CH ${FR:+--fluency $FR} --rejects ${EP}_rejects.csv -o $PB/report/${EP}_zh_$(date +%Y%m%d)_v2.md
    cp $LAST $PB/changes/${EP}_zh_$(date +%Y%m%d)_v2_full.csv
    python3 - <<EOF
import csv,glob
rows={}
for p in sorted(glob.glob('${EP}_changes*.csv')):
    for r in csv.DictReader(open(p,encoding='utf-8')):
        if r['lid'] in rows: rows[r['lid']]['new']=r['new']; rows[r['lid']]['reason']+='；'+r['reason']
        else: rows[r['lid']]=r
rows={k:v for k,v in rows.items() if v['old']!=v['new']}
w=csv.DictWriter(open('$PB/changes/${EP}_zh_$(date +%Y%m%d)_v2.csv','w',encoding='utf-8',newline=''),fieldnames=['ep','cid','idx','lid','old','new','reason']); w.writeheader(); w.writerows(sorted(rows.values(),key=lambda r:int(r['lid'])))
print('changes',len(rows))
EOF
    ;;
esac
