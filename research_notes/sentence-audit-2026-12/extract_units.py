"""Split blog posts into numbered audit units (every sentence, heading, list item, table row, schema string)."""
import sys, os, re, json, importlib.util, yaml
spec = importlib.util.spec_from_file_location('cs', '/home/user/quotr/.claude/scripts/claim_sweep.py')
cs = importlib.util.module_from_spec(spec); spec.loader.exec_module(cs)
B, OUT = sys.argv[1], sys.argv[2]
POSTS = json.loads(sys.argv[3])  # {"BP-01": "file.md", ...}
SKIP_KEYS = {'@context','@type','@id','url','image','logo','datePublished','dateModified','inLanguage','sameAs','item','position','priceCurrency'}

def tags(text):
    out = []
    for cid, rx, verdict, ctx in cs.PATTERNS:
        if rx.search(text) and (not ctx or cs.CTX_RE.search(text)):
            v = verdict
            if cid in cs.DISCLOSED and v in cs.FLAGGED and cs.DISCLOSED[cid].search(text): v = 'review'
            out.append(f'{cid}:{v}')
    return sorted(set(out))

def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in SKIP_KEYS: continue
            yield from walk(v, f'{path}.{k}' if path else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, f'{path}[{i}]')
    elif isinstance(o, str) and len(o.strip()) > 1:
        yield path, o

for bp, fn in POSTS.items():
    text = open(os.path.join(B, fn), encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---[ \t]*\n', text, re.S)
    fm = yaml.safe_load(m.group(1)); body = text[m.end():]
    body_start_line = text[:m.end()].count('\n') + 1
    units = []
    def add(kind, t, line, where):
        t = t.strip()
        if not t or not re.search(r'[A-Za-z0-9]', t): return
        units.append(dict(id=f'{bp}-S{len(units)+1:03d}', kind=kind, where=where, line=line, text=t, registry=tags(t)))
    for k in ('title', 'description'):
        if fm.get(k):
            for para in str(fm[k]).split('\n'):
                for a, b in cs.sentences(para): add('meta', para[a:b], None, f'frontmatter.{k}')
    for k in ('bannerImageAlt', 'postBannerImageAlt'):
        if fm.get(k): add('alt-text', str(fm[k]), None, f'frontmatter.{k}')
    if fm.get('schemaJsonLd'):
        try:
            raw_ld = re.sub(r'^\s*<script[^>]*>|</script>\s*$', '', fm['schemaJsonLd'].strip())
            for path, s in walk(json.loads(raw_ld)):
                for a, b in cs.sentences(s) if len(s) > 200 else [(0, len(s))]:
                    add('schema', s[a:b], None, 'schemaJsonLd.' + path)
        except Exception as e:
            add('schema', fm['schemaJsonLd'][:300], None, f'schemaJsonLd (not valid JSON: {e})')
    in_code = False
    for i, raw in enumerate(body.split('\n')):
        ln = body_start_line + i
        line = raw.rstrip()
        if line.strip().startswith('```'): in_code = not in_code; continue
        if in_code or not line.strip() or re.fullmatch(r'\s*(-{3,}|\*{3,})\s*', line): continue
        if re.fullmatch(r'\s*\|?[\s:|-]+\|?\s*', line): continue  # table separator
        s = line.strip()
        if s.startswith('|'): add('table-row', s, ln, 'body'); continue
        if re.match(r'#{1,6}\s', s): add('heading', s, ln, 'body'); continue
        img = re.fullmatch(r'!\[([^\]]*)\]\([^)]*\)', s)
        if img: add('alt-text', img.group(1), ln, 'body image'); continue
        if s.startswith('<'):
            plain = re.sub(r'<[^>]+>', ' ', s).strip()
            if plain: add('html', s, ln, 'body')
            continue
        kind = 'list-item' if re.match(r'([-*+]|\d+\.)\s', s) else 'quote' if s.startswith('>') else 'sentence'
        for a, b in cs.sentences(line):
            add(kind, line[a:b], ln, 'body')
    for u in units:
        assert u['where'] != 'body' or u['text'] in text, u
    json.dump(dict(post=bp, file=fn, slug=fm.get('slug'), title=fm.get('title'), pubDate=str(fm.get('pubDate')),
                   updatedDate=str(fm.get('updatedDate')), authors=fm.get('authors'), units=units),
              open(os.path.join(OUT, f'{bp}.units.json'), 'w'), indent=1, ensure_ascii=False)
    print(bp, len(units), 'units', sum(1 for u in units if u['registry']), 'registry-tagged')
