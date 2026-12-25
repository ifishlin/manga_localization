#!/usr/bin/env python3
"""把 studio 每一集的中文旁白抽成語料：ep, cell, text。找口頭禪。"""
import json, glob, os, re, collections, sys
ROOT = '/Volumes/Fish/personal/stickman_pipeline/studio/data/how_to_survive_history'
OUT = '/private/tmp/claude-501/s/144943756547/scratchpad/deai'

def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, path + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, path + f'[{i}]')
    elif isinstance(o, str):
        yield path, o

corpus = []
for d in sorted(glob.glob(ROOT + '/EP*/'), key=lambda p: int(re.search(r'EP(\d+)', p).group(1))):
    ep = os.path.basename(d.rstrip('/'))
    sb = os.path.join(d, 'storyboard.json')
    if not os.path.exists(sb): continue
    j = json.load(open(sb, encoding='utf-8'))
    keys = collections.Counter()
    for path, s in walk(j):
        key = path.split('/')[-1].split('[')[0]
        if re.search(r'[\u4e00-\u9fff]', s) and len(s) >= 4:
            keys[key] += 1
            corpus.append((ep, path, key, s))
    print(ep, 'zh strings by key:', dict(keys.most_common(6)))
json.dump(corpus, open(OUT + '/corpus_raw.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('total', len(corpus))
