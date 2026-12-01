import sys, json, os
A = '/tmp/claude-0/-home-user/765442b9-1db0-54d6-b012-5fc7cd07545b/scratchpad/audit'
CLASSES = {'quotr-fact','competitor-fact','external-fact','attributed-quote','definition','opinion-advice','structural'}
VERDICTS = {'supported','registry-ok','wrong','outdated','blocked','never-use','unsupported','needs-quotr','misleading','n/a'}
OKV = {'supported','registry-ok','n/a'}
bad = 0
for bp in sys.argv[1:]:
    units = json.load(open(f'{A}/{bp}.units.json'))['units']
    try: res = json.load(open(f'{A}/{bp}.audit.json'))['results']
    except Exception as e: print(bp, 'cannot read audit:', e); bad += 1; continue
    ids = [u['id'] for u in units]; got = [r.get('id') for r in res]
    miss = [i for i in ids if i not in got]; extra = [i for i in got if i not in ids]
    dup = sorted({i for i in got if got.count(i) > 1})
    probs = []
    for r in res:
        if r.get('class') not in CLASSES: probs.append(f"{r.get('id')}: class {r.get('class')}")
        if r.get('verdict') not in VERDICTS: probs.append(f"{r.get('id')}: verdict {r.get('verdict')}")
        if r.get('verdict') not in OKV and not r.get('fix'): probs.append(f"{r.get('id')}: problem without fix")
        if r.get('verdict') not in OKV and r.get('severity') not in ('high','medium','low'): probs.append(f"{r.get('id')}: problem without severity")
        if r.get('verdict') == 'supported' and 'http' not in (r.get('evidence') or ''): probs.append(f"{r.get('id')}: supported without URL")
    for label, xs in (('missing', miss), ('extra', extra), ('duplicate', dup)):
        if xs: print(bp, label, len(xs), xs[:10])
    for p in probs[:15]: print(bp, p)
    if miss or extra or dup or probs: bad += 1
    else: print(bp, 'OK', len(res), 'results')
sys.exit(1 if bad else 0)
