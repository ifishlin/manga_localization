import csv, json, re, subprocess, sys, glob
sys.path.insert(0, './pylib'); import zhconv
D = '/private/tmp/claude-501/s/144943756547/scratchpad/deai/run3'
pats = json.load(open('sloplint/rules/patterns.json', encoding='utf-8'))
def sloplint(text):
    w = 0; hits = {}
    for p in pats['patterns']:
        if p.get('type') == 'regex' and p.get('regex'):
            n = len(re.findall(p['regex'], text, flags=re.M))
            if n: hits[p['name']] = n; w += p['weight'] * n
        elif p.get('type') == 'density':
            pass
    return round(100 * w / (w + 6.0), 1), hits
def hanyu(path):
    out = subprocess.run([sys.executable, '-I', 'hanyu-skill/scripts/hanyu_detect.py', '--json', path], capture_output=True, text=True)
    try: return json.loads(out.stdout)
    except Exception: return {'raw': out.stdout[:300], 'err': out.stderr[:300]}
rows = []
for e in range(1, 6):
    ep = f'EP{e}'
    before = [r['text'] for r in csv.DictReader(open(f'{D}/{ep}_zh_lines.csv', encoding='utf-8'))]
    last = sorted(glob.glob(f'{D}/{ep}_v*.csv'), key=lambda p: int(p.rsplit('_v', 1)[1].split('.')[0]))[-1]
    after = [r['text'] for r in csv.DictReader(open(last, encoding='utf-8'))]
    res = {}
    for tag, lines in (('before', before), ('after', after)):
        t = zhconv.convert('\n'.join(lines).replace('（停）', ''), 'zh-cn')
        fn = f'{ep}_{tag}.txt'; open(fn, 'w', encoding='utf-8').write(t)
        s, hits = sloplint(t); h = hanyu(fn)
        res[tag] = {'sloplint': s, 'sloplint_hits': hits, 'hanyu': h}
    rows.append((ep, res))
json.dump(rows, open('result.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for ep, res in rows:
    hb, ha = res['before']['hanyu'], res['after']['hanyu']
    print(ep, 'sloplint', res['before']['sloplint'], '->', res['after']['sloplint'], '| hanyu', hb.get('score', hb.get('total', hb)), '->', ha.get('score', ha.get('total', ha)))
print(json.dumps(rows[0][1]['before']['hanyu'], ensure_ascii=False)[:1200])
