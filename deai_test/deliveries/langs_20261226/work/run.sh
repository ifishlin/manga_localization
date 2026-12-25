#!/bin/bash
# 用法：run.sh EP1 <col> <lang> <kind> <stage> [round]
#   s2 r : parse + verify + fluency-prompt   s3 r : fluency-parse + verify + check(r+1)
set -e
EP=$1; COL=$2; LANG=$3; KIND=$4; ST=$5; R=${6:-1}
D=/private/tmp/claude-501/s/144943756547/scratchpad/langs
T=$HOME/.claude/skills/narration-localization/tools/deai_check.py
P=$HOME/.claude/skills/narration-localization/prompts
PB=/Volumes/Fish/personal/manga_localization/phrasebook
cd $D
B=${EP}_${COL}
L=${B}_lines.csv
if [ "$R" = 1 ]; then IN=$L; else IN=${B}_v$((R-1)).csv; fi
NL=""; [ "$KIND" = fit ] && NL="--no-longer"
case $ST in
  s2)
    python3 $T parse ${B}_reply$R.txt --lines $IN -o ${B}_edited$R.csv
    python3 $T verify $L ${B}_edited$R.csv --lang $LANG $NL -o ${B}_v$R.csv --changes ${B}_changes$R.csv --report ${B}_check$R.json --rejects ${B}_rejects.csv
    python3 $T fluency-prompt $IN ${B}_v$R.csv --lang $LANG --template $P/11_deai_fluency_review.md -o ${B}_fprompt$R.txt ;;
  s3)
    python3 $T fluency-parse ${B}_freply$R.txt --lines ${B}_v$R.csv --orig $IN --reasons ${B}_edited$R.csv -o ${B}_edited${R}f.csv
    python3 $T verify $L ${B}_edited${R}f.csv --lang $LANG $NL -o ${B}_v$R.csv --changes ${B}_changes$R.csv --report ${B}_check$R.json
    python3 $T check ${B}_v$R.csv --lang $LANG --ep $EP --pb $PB --kind $KIND -o ${B}_check$((R+1)).md --json ${B}_check$((R+1)).json || true
    sed -n 3,9p ${B}_check$((R+1)).md ;;
esac
