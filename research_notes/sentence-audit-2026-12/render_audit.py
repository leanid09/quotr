import json, os, glob, re, collections, sys
A = '/tmp/claude-0/-home-user/765442b9-1db0-54d6-b012-5fc7cd07545b/scratchpad/audit'
V = '/home/user/quotr/geo-brain/02-current-state/sentence-audits'
ART = '/home/user/quotr/geo-brain/02-current-state/articles'
CLAIMS = '/home/user/quotr/geo-brain/00-quotr/claims'
DATE = '2026-12-01'
os.makedirs(V, exist_ok=True)
SEV = {'high': 0, 'medium': 1, 'low': 2, '': 3}
OKV = {'supported', 'registry-ok', 'n/a'}
VERDICT_ORDER = ['wrong', 'never-use', 'outdated', 'misleading', 'unsupported', 'blocked', 'needs-quotr', 'supported', 'registry-ok', 'n/a']
arts = {os.path.basename(f).split(' ')[0]: os.path.basename(f)[:-3] for f in glob.glob(ART + '/BP-*.md')}
claims = {os.path.basename(f).split(' ')[0]: os.path.basename(f)[:-3] for f in glob.glob(CLAIMS + '/CLM-*.md')}

def cell(s):
    s = re.sub(r'\s+', ' ', str(s or '')).strip()
    s = s.replace('|', '\\|').replace('[[', '[​[').replace(']]', ']​]')
    return s

def clm_links(ids):
    out = []
    for c in ids or []:
        c = c.split(':')[0].strip()
        out.append(f'[[{claims[c]}\\|{c}]]' if c in claims else c)
    return ', '.join(out)

def evid(s):
    s = cell(s)
    for c, n in claims.items():
        s = re.sub(rf'\b{c}\b(?![^\[]*\]\])', f'[[{n}\\|{c}]]', s, count=1)
    return s

summary = []
for uf in sorted(glob.glob(A + '/BP-*.units.json')):
    U = json.load(open(uf)); bp = U['post']
    af = uf.replace('.units.json', '.audit.json')
    if not os.path.exists(af):
        print('missing', bp); continue
    R = {r['id']: r for r in json.load(open(af))['results']}
    rows = [(u, R[u['id']]) for u in U['units']]
    vc = collections.Counter(r['verdict'] for _, r in rows)
    cc = collections.Counter(r['class'] for _, r in rows)
    sc = collections.Counter(r.get('severity') for _, r in rows if r['verdict'] not in OKV)
    factual = [x for x in rows if x[1]['class'] not in ('structural', 'opinion-advice')]
    probs = sorted([x for x in rows if x[1]['verdict'] not in OKV], key=lambda x: (SEV.get(x[1].get('severity', ''), 3), VERDICT_ORDER.index(x[1]['verdict']), x[0]['id']))
    verified = sum(1 for _, r in factual if r['verdict'] in ('supported', 'registry-ok'))
    name = f'{bp} sentence audit'
    art = arts.get(bp)
    L = ['---', 'type: log',
         f"description: 'Sentence-by-sentence fact audit of {bp} ({cell(U['title'])[:90].replace(chr(39), '')}): {len(rows)} units, {len(probs)} problems.'",
         f'last_verified: {DATE}', 'cssclasses:', '- wide', '---',
         f'# {bp} sentence audit', '',
         '> [!abstract] What this page is for',
         f"> Every sentence, heading, list item, table row and schema string of {('[[' + art + '|' + bp + ']]') if art else bp} (`{U['slug']}`), checked as a claim. Audit run {DATE} against the [[Claim registry]], saved live pages and web sources. Method: [[Sentence audit 2026-12]].", '',
         f"**Post:** [{cell(U['title'])}](https://quotr.ai/blog/{U['slug']}/) · published {U['pubDate'][:10]}" + (f" · updated {U['updatedDate'][:10]}" if U['updatedDate'] not in ('None', '') else '') + f" · source file `{U['file']}`", '',
         '## Result', '',
         f"- **{len(rows)} units audited**, {len(factual)} of them factual claims (the rest are headings, links, opinion or advice).",
         f"- **{verified} of {len(factual)} factual claims verified** ({round(100*verified/max(1,len(factual)))}%): {vc['supported']} against a source, {vc['registry-ok']} against the claim registry.",
         f"- **{len(probs)} problems**: " + ', '.join(f"{sc[k]} {k}" for k in ('high', 'medium', 'low') if sc[k]) + '.',
         '', '| Verdict | Units |', '|---|---|']
    L += [f'| {v} | {vc[v]} |' for v in VERDICT_ORDER if vc[v]]
    L += ['', '## Problems to fix (most serious first)', '']
    if probs:
        L += ['| # | Severity | Verdict | Sentence (exact) | What is wrong | Fix |', '|---|---|---|---|---|---|']
        L += [f"| {u['id'].split('-S')[1]} | {r.get('severity','')} | {r['verdict']} | {cell(u['text'])} | {evid(r.get('evidence'))} | {cell(r.get('fix'))} |" for u, r in probs]
    else:
        L.append('None.')
    L += ['', '## Every unit', '',
          '`#` is the unit number. `where`: body line number, frontmatter field or schema path. Claims: registry IDs the unit relies on.', '',
          '| # | Where | Kind | Class | Verdict | Text | Claims | Evidence |', '|---|---|---|---|---|---|---|---|']
    for u, r in rows:
        where = f"line {u['line']}" if u['line'] else u['where'].replace('schemaJsonLd.', 'schema ').replace('frontmatter.', '')
        L.append(f"| {u['id'].split('-S')[1]} | {cell(where)[:40]} | {u['kind']} | {r['class']} | {r['verdict']} | {cell(u['text'])} | {clm_links(r.get('claim_ids'))} | {evid(r.get('evidence'))} |")
    L += ['', '## Related', '', f"- {('[[' + art + ']]') if art else bp} · [[Sentence audit 2026-12]] · [[Claim registry]] · [[Blog claim sweep]]", '']
    open(f'{V}/{name}.md', 'w').write('\n'.join(L))
    summary.append(dict(bp=bp, art=art, name=name, title=U['title'], slug=U['slug'], n=len(rows), factual=len(factual), verified=verified,
                        probs=len(probs), sev=sc, vc=vc, top=[(u, r) for u, r in probs[:3]]))
    # link from the article note
    if art:
        p = f'{ART}/{art}.md'; t = open(p).read()
        line = f'> [!check] Sentence audit {DATE}: [[{name}]] ({len(probs)} problems, {sc["high"]} high).'
        if f'[[{name}]]' not in t:
            t = re.sub(r'(\n# [^\n]*\n)', lambda m: m.group(1) + '\n' + line + '\n', t, count=1)
            open(p, 'w').write(t)
json.dump([{k: (dict(v) if isinstance(v, collections.Counter) else v) for k, v in s.items() if k != 'top'} for s in summary],
          open(A + '/summary.json', 'w'), indent=1, default=str)
for s in summary:
    print(s['bp'], s['n'], 'units', s['factual'], 'factual', s['verified'], 'verified', s['probs'], 'problems', dict(s['sev']))
