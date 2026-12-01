#!/usr/bin/env python3
"""Claim sweep: check the claim registry and map every claim to the blog sentences that state it.

Run from the vault root:
    python3 .claude/scripts/claim_sweep.py --blog <path to Quotr blog>/src/content/blog

The blog path can also be set with the QUOTR_BLOG_DIR environment variable. Without it, the
script looks for ../Quotr-GEO-AEO/blog/src/content/blog next to this vault.

What it does
1. For every claim note (geo-brain/00-quotr/claims/, type: claim) that has a `snapshot`, checks
   that `verbatim` is an exact substring of the saved source copy. A miss is reported as a problem.
2. Scans every blog post (frontmatter and body) with the patterns below. Each hit records the exact
   sentence from the post source and a verdict:
     ok         states the registered claim
     conflict   states a different value from the registered claim
     blocked    states a TO CONFIRM fact as settled (must not be published as fact)
     never-use  uses rejected wording
     review     mentions the topic; a person decides
3. Rewrites the generated "Where it appears on the blog" section of each claim note and its
   blog_posts / blog_flags / articles properties, and regenerates [[Blog claim sweep]].

Patterns live here, not in the notes, so the consultant never edits a regular expression.
When a claim's registered value changes, update its patterns in the same commit.
Standard library + PyYAML only.
"""
import os, re, sys, glob, datetime, argparse
try:
    import yaml
except ImportError:
    sys.exit('PyYAML is missing: run "pip install pyyaml" and try again.')

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CLAIMS_DIR = os.path.join(ROOT, 'geo-brain/00-quotr/claims')
ARTICLES_DIR = os.path.join(ROOT, 'geo-brain/02-current-state/articles')
REPORT = os.path.join(ROOT, 'geo-brain/02-current-state/Blog claim sweep.md')
START, END = '<!-- claim-sweep:start -->', '<!-- claim-sweep:end -->'
CTX = r'quotr|\bour\b|\bwe\b|\bwe\'|\bus\b'          # sentence must be about Quotr
RANK = {'never-use': 4, 'conflict': 3, 'blocked': 2, 'review': 1, 'ok': 0}
FLAGGED = {'never-use', 'conflict', 'blocked'}

# (claim id, regex, verdict, needs Quotr context in the same sentence)
P = [
    ('CLM-001', r'FLOZ', 'ok', False),
    ('CLM-002', r'quotr\.io\b', 'review', False),
    ('CLM-004', r'Lite[^.|;]{0,40}\$79\.90?\b', 'ok', False),
    ('CLM-004', r'\bLite\b(?!\))[^.|;(]{0,25}\$(?!79\.9|828|69\b|69\.00|299\.9|2,999)\d[\d,.]*\s*(?:/|per)\s*(?:seat|user|mo)', 'conflict', True),
    ('CLM-005', r'Plus[^.|;]{0,40}\$299\.90?\b', 'ok', False),
    ('CLM-005', r'(?:from|starting at|starts at|start at)\s*\$299', 'never-use', True),
    ('CLM-058', r'\$828\b|\$2,999\b', 'ok', False),
    ('CLM-006', r'Enterprise[^.|;]{0,30}custom', 'ok', True),
    ('CLM-007', r'7-day (?:free )?trial', 'ok', False),
    ('CLM-007', r'\b(?:14|21|30)-day (?:free )?trial', 'review', True),
    ('CLM-068', r'30 days free|holiday offer', 'ok', False),
    ('CLM-008', r'2,000 sq ?ft[^.]{0,40}credit', 'conflict', False),
    ('CLM-009', r'\$0?\.25\s*(?:/|per)\s*(?:sq|square)', 'ok', False),
    ('CLM-010', r'\$0?\.10\s*(?:/|per)\s*(?:sq|square)', 'ok', False),
    ('CLM-009', r'\$0?\.(?!25|10)\d\d\s*(?:/|per)\s*(?:sq|square)', 'review', True),
    ('CLM-012', r'procurement is (?:fully )?optional', 'ok', False),
    ('CLM-013', r'door[- ]to[- ]door|\bDDP\b|duty[- ]paid', 'ok', True),
    ('CLM-014', r'Hanyang Liu|Junzhe Shi', 'ok', False),
    ('CLM-015', r'SkyDeck', 'ok', False),
    ('CLM-016', r'Llama Ventures', 'ok', False),
    ('CLM-016', r'Lava Ventures', 'conflict', False),
    ('CLM-017', r'\bAlphaX\b|BiltWise|Salisbury Moore|Construction Inspection Specialists', 'ok', False),
    ('CLM-018', r'RL Electric', 'ok', False),
    ('CLM-019', r'Saratoga|Myren', 'ok', False),
    ('CLM-020', r'Monte Sereno|Stratford', 'ok', False),
    ('CLM-021', r'Hillsborough|Skyfarm', 'ok', False),
    ('CLM-022', r'FireTips', 'ok', False),
    ('CLM-023', r'Vanderbilt', 'ok', False),
    ('CLM-024', r'Section 232', 'review', False),
    ('CLM-025', r'50\s?%[^.]{0,80}(?:January 1, 2027|Jan\. 1, 2027|2027)', 'ok', False),
    ('CLM-025', r'50\s?%[^.]{0,80}(?:January 1, 2026|Jan\. 1, 2026)', 'conflict', False),
    ('CLM-029', r'\bIEEPA\b', 'review', False),
    ('CLM-032', r'PlanSwift[^.]{0,60}Trimble|Trimble[^.]{0,60}PlanSwift', 'review', False),
    ('CLM-032', r'confirm with Trimble|Trimble\'s PlanSwift|PlanSwift \(Trimble\)|PlanSwift by Trimble', 'conflict', False),
    ('CLM-036', r'PlanSwift[^.|]{0,60}\$[\d,]+', 'review', False),
    ('CLM-036', r'\$1,749', 'conflict', False),
    ('CLM-036', r'PlanSwift[^.]{0,80}(?:not published|quote-based|isn.t published)', 'conflict', False),
    ('CLM-034', r'Togal[^.|]{0,60}\$\d[\d,]*', 'review', False),
    ('CLM-035', r'Handoff[^.|]{0,60}\$\d[\d,]*', 'review', False),
    ('CLM-037', r'Beam[^.|]{0,60}\$\d[\d,]*', 'review', False),
    ('CLM-037', r'Beam[^.|]{0,60}(?:quote-based|not published|custom quote only)|beamai\.com', 'conflict', False),
    ('CLM-038', r'Kreo[^.|]{0,60}\$\d[\d,]*', 'review', False),
    ('CLM-033', r'STACK[^.|]{0,80}\b[\d,]{3,}\+? reviews', 'review', False),
    ('CLM-044', r'(?:based|headquartered|offices?) in (?:San Francisco|Berkeley)|(?:San Francisco|Berkeley)-based', 'blocked', True),
    ('CLM-045', r'founded in 202[2-5]|since (?:its founding in )?202[2-4]\b', 'blocked', True),
    ('CLM-046', r'\$\s?(?:3\.5|4|5)\s?(?:M\b|million)|\$200,?000|\$200K', 'blocked', True),
    ('CLM-062', r'\$190\s?K', 'never-use', False),
    ('CLM-063', r'1\s?% acceptance', 'never-use', False),
    ('CLM-047', r'\b(?:220|50|30)\+? (?:vetted |audited |verified |overseas )?(?:factories|manufacturers)', 'blocked', True),
    ('CLM-048', r'40\s?(?:–|-|to)\s?5[05]\s?(?:%|percent)|up to 50\s?% (?:savi|below|less)|50\s?% below retail', 'blocked', True),
    ('CLM-049', r'(?:as fast as|within|in as little as|in)\s+24 hours|\b72 hours|\b24\s?(?:–|-|to)\s?48 hours', 'blocked', True),
    ('CLM-049', r'(?:pro ?formas?|estimates?|estimating|takeoffs?)[^.]{0,60}\b[1-5]\s?(?:–|-|to)\s?[2-7] business days|\b[1-5]\s?(?:–|-|to)\s?[2-7] business days[^.]{0,40}(?:pro ?formas?|estimates?)', 'review', True),
    ('CLM-050', r'any US port|coast to coast|CA jobsite|California jobsites?', 'blocked', True),
    ('CLM-051', r'9[0-9]\s?(?:–|-|to)\s?99\s?%|9[5-9]\s?% (?:estimate )?accura', 'blocked', True),
    ('CLM-052', r'8[0-9]\s?(?:–|-|to)\s?8[0-9]\s?%', 'blocked', True),
    ('CLM-053', r'\$1\.2\s?(?:B\b|billion)|300\+ projects', 'blocked', False),
    ('CLM-054', r'\b90 days\b|\b(?:8|10|12)\s?(?:–|-|to)\s?1[0-6] weeks', 'blocked', True),
    ('CLM-055', r'windows, doors, cabinetry', 'ok', False),
    ('CLM-056', r'no install|runs? in (?:any|a|your) (?:web )?browser|\bmacOS\b|\bon (?:a )?Macs?\b|run on Mac', 'blocked', True),
    ('CLM-056', r'(?<![/\-])browser-(?:based|first)', 'review', True),
    ('CLM-057', r'export[^.]{0,40}\bExcel\b|\bExcel\b[^.]{0,30}export', 'blocked', True),
    ('CLM-059', r'\b26 (?:sub-)?trades|\b23 trades', 'blocked', False),
    ('CLM-060', r'\bSolo\b[^.]{0,20}\$|\$499\.9|1[- ]User Plan|2\s?(?:–|-)\s?10 Users? Plan|Team plan[^.]{0,20}\$', 'never-use', False),
    ('CLM-061', r'Quotr ?Pro\b', 'review', False),
    ('CLM-064', r'up to 80\s?%|up to 90\s?%|90\s?% faster|\b\d{1,2}x faster|\b\d{2}\s?% faster', 'never-use', True),
    ('CLM-065', r'easily integrates? with|industry-standard encryption', 'never-use', False),
    ('CLM-066', r'not software or estimating', 'never-use', False),
    ('CLM-067', r'(?:G2|Capterra)[^.]{0,60}(?:rating|reviews?|stars?)|award-winning|\b4\.[0-9]\s?(?:/\s?5|stars?)', 'review', True),
]
PATTERNS = [(cid, re.compile(rx, re.I), verdict, ctx) for cid, rx, verdict, ctx in P]
# A flagged sentence that carries the disclosure the registry asks for drops to "review".
DISCLOSED = {'CLM-051': re.compile(r'internal(?:ly)?[ -]benchmark', re.I),
             'CLM-052': re.compile(r'internal(?:ly)?[ -]benchmark', re.I)}
CTX_RE = re.compile(CTX, re.I)
SENT_END = re.compile(r'(?<=[.!?])\s+(?=[A-Z*\[\(“"_])')


def split_fm(text):
    if not text.startswith('---\n'):
        return {}, '', text
    m = re.search(r'\n---[ \t]*\n|\n---(?=[^-\n])', text[3:])
    if not m:
        return {}, '', text
    end = 3 + m.start()
    raw = text[4:end]
    try:
        fm = yaml.safe_load(raw) or {}
    except yaml.YAMLError:
        fm = {'draft': True} if re.search(r'^draft:\s*true', raw, re.M) else {}
    return (fm if isinstance(fm, dict) else {}), raw, text[3 + m.end():]


def dump_fm(fm):
    return yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=100000, default_flow_style=False)


def sentences(line):
    """Yield (start, end) spans of sentences in one line."""
    pos = 0
    for m in SENT_END.finditer(line):
        yield pos, m.start()
        pos = m.end()
    yield pos, len(line)


def clip(line, s, e, ms, me, width=320):
    """Exact substring of the line around the match, at most ~width characters."""
    if e - s <= width:
        return line[s:e].strip()
    a = max(s, ms - width // 2)
    b = min(e, me + width // 2)
    while a > s and line[a - 1] != ' ':
        a -= 1
    while b < e and line[b:b + 1] not in (' ', ''):
        b += 1
    return line[a:b].strip()


def load_articles():
    by_slug = {}
    for f in glob.glob(os.path.join(ARTICLES_DIR, '*.md')):
        fm, _, _ = split_fm(open(f, encoding='utf-8').read())
        url = (fm.get('quotr_url') or '').rstrip('/')
        if url:
            by_slug[url.rsplit('/', 1)[-1].lower()] = os.path.basename(f)[:-3]
    return by_slug


def scan(blog_dir):
    posts, hits = [], {}
    for f in sorted(glob.glob(os.path.join(blog_dir, '*.md')) + glob.glob(os.path.join(blog_dir, '*.mdx'))):
        text = open(f, encoding='utf-8').read()
        fm, _, _ = split_fm(text)
        if fm.get('draft') is True:
            continue
        slug = str(fm.get('slug') or os.path.splitext(os.path.basename(f))[0]).strip('/').lower()
        posts.append(dict(slug=slug, file=os.path.basename(f), title=fm.get('title', slug)))
        seen = {}
        for line in text.split('\n'):
            spans = list(sentences(line))
            for cid, rx, base_verdict, needs_ctx in PATTERNS:
                for m in rx.finditer(line):
                    verdict = base_verdict
                    s, e = next(((a, b) for a, b in spans if a <= m.start() < max(b, a + 1)), (0, len(line)))
                    sent = line[s:e]
                    if needs_ctx and not CTX_RE.search(sent):
                        continue
                    if cid in DISCLOSED and verdict in FLAGGED and DISCLOSED[cid].search(sent):
                        verdict = 'review'
                    quote = clip(line, s, e, m.start(), m.end())
                    assert quote in text
                    key = (cid, quote)
                    if key not in seen or RANK[verdict] > RANK[seen[key]]:
                        seen[key] = verdict
        for (cid, quote), verdict in seen.items():
            hits.setdefault(cid, []).append(dict(slug=slug, quote=quote, verdict=verdict))
    return posts, hits


def cell(s):
    return s.replace('|', '\\|').replace('[[', '[​[').replace(']]', ']​]').replace('\n', ' ')


def post_ref(slug, arts):
    return f'[[{arts[slug]}\\|{arts[slug].split(" ")[0]}]]' if slug in arts else f'`{slug}` (no BP note)'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--blog', default=os.environ.get('QUOTR_BLOG_DIR'))
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    a = ap.parse_args()
    blog = a.blog or os.path.join(ROOT, '..', 'Quotr-GEO-AEO', 'blog', 'src', 'content', 'blog')
    if not os.path.isdir(blog):
        sys.exit(f'Blog folder not found: {blog}\nPass --blog <path>/src/content/blog or set QUOTR_BLOG_DIR.')

    problems = []
    arts = load_articles()
    posts, hits = scan(blog)
    notes = sorted(glob.glob(os.path.join(CLAIMS_DIR, 'CLM-*.md')))
    summary = []
    for f in notes:
        text = open(f, encoding='utf-8').read()
        fm, _, body = split_fm(text)
        cid = fm.get('id')
        snap = fm.get('snapshot')
        if snap:
            p = os.path.join(ROOT, snap)
            if not os.path.exists(p):
                problems.append(f'{cid}: snapshot {snap} is missing')
            elif fm.get('verbatim') and fm['verbatim'] not in open(p, encoding='utf-8').read():
                problems.append(f'{cid}: verbatim is NOT an exact substring of {snap}')
        rows = sorted(hits.get(cid, []), key=lambda h: (-RANK[h['verdict']], h['slug']))
        flagged = [h for h in rows if h['verdict'] in FLAGGED]
        nposts = len({h['slug'] for h in rows})
        fm['blog_posts'] = nposts
        fm['blog_flags'] = len(flagged)
        fm['articles'] = sorted({f'[[{arts[h["slug"]]}|{arts[h["slug"]].split(" ")[0]}]]' for h in flagged if h['slug'] in arts})
        lines = [START, '',
                 f'_Generated by `claim_sweep.py` on {a.date} from {len(posts)} blog posts. Do not edit by hand: re-run the script._', '']
        if not rows:
            lines.append('No blog post states this claim.')
        else:
            counts = {}
            for h in rows:
                counts[h['verdict']] = counts.get(h['verdict'], 0) + 1
            lines.append(f'**{nposts} posts, {len(rows)} sentences** · ' + ' · '.join(f'{k}: {v}' for k, v in sorted(counts.items(), key=lambda kv: -RANK[kv[0]])))
            lines += ['', '| Post | Verdict | Sentence (exact text from the post source) |', '|---|---|---|']
            lines += [f'| {post_ref(h["slug"], arts)} | {h["verdict"]} | {cell(h["quote"])} |' for h in rows]
        lines += ['', END]
        block = '\n'.join(lines)
        if START in body:
            body = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: block, body, flags=re.S)
        else:
            body = body.rstrip('\n') + '\n\n## Where it appears on the blog\n\n' + block + '\n'
        open(f, 'w', encoding='utf-8').write('---\n' + dump_fm(fm) + '---\n' + body)
        fm['_note'] = os.path.basename(f)[:-3]
        summary.append((cid, fm, nposts, rows, flagged))

    write_report(a.date, posts, arts, summary, os.path.relpath(blog, ROOT))
    for p in problems:
        print('-', p)
    total_flags = sum(len(s[4]) for s in summary)
    print(f'Swept {len(posts)} posts against {len(notes)} claims: {sum(len(s[3]) for s in summary)} sentences, '
          f'{total_flags} flagged; {len(problems)} verbatim problem{"s" if len(problems) != 1 else ""}')
    return 1 if problems else 0


def write_report(date, posts, arts, summary, blog_rel):
    by_post = {}
    names = {cid: fm['_note'] for cid, fm, _, _, _ in summary}
    for cid, fm, _, rows, flagged in summary:
        for h in flagged:
            by_post.setdefault(h['slug'], []).append((cid, h['verdict']))
    title = {p['slug']: p['title'] for p in posts}
    out = ['---', 'type: log',
           'description: Generated map of which blog posts state which registered claims, and which sentences need fixing. Re-run claim_sweep.py; do not edit by hand.',
           'aliases:', '- Claim sweep', 'cssclasses:', '- wide', '---',
           '# Blog claim sweep', '',
           '> [!abstract] What this page is for',
           f'> The fix queue that links [[Claim registry|registered claims]] to the exact blog sentences that state them. Generated by `.claude/scripts/claim_sweep.py` on {date} from {len(posts)} published posts. Each claim note has the full sentence list.',
           '', '> [!warning] Generated page',
           '> Do not edit by hand. Fix the post (or the claim), then re-run the script.', '',
           '## Verdicts', '',
           '| Verdict | Meaning | Action |', '|---|---|---|',
           '| never-use | Rejected wording | Remove from the post |',
           '| conflict | Different value from the registered claim | Correct the post to the registered value |',
           '| blocked | States a TO CONFIRM fact as settled | Remove or soften until Quotr decides; then re-run |',
           '| review | Mentions the topic | A person checks the sentence |',
           '| ok | States the registered claim | Nothing; the post now depends on this claim |', '',
           '## Fix queue: posts with flagged sentences', '',
           '| Post | Flagged | Claims |', '|---|---|---|']
    for slug, items in sorted(by_post.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        ids = {}
        for cid, v in items:
            ids[cid] = ids.get(cid, 0) + 1
        claims = ', '.join(f'[[{names[c]}\\|{c}]]' + (f' ×{n}' if n > 1 else '') for c, n in sorted(ids.items()))
        out.append(f'| {post_ref(slug, arts)} {cell(str(title.get(slug, "")))[:80]} | {len(items)} | {claims} |')
    out += ['', '## By claim', '', '| Claim | Status | Posts | Flagged |', '|---|---|---|---|']
    for cid, fm, nposts, rows, flagged in sorted(summary, key=lambda s: (-len(s[4]), s[0])):
        if rows:
            out.append(f'| [[{fm["_note"]}\\|{cid}]] {cell(fm.get("claim", ""))[:90]} | {fm.get("status")} | {nposts} | {len(flagged)} |')
    missing = sorted(p['slug'] for p in posts if p['slug'] not in arts)
    out += ['', f'## Posts with no BP note ({len(missing)})', '',
            'These live posts have no health record in [[Blog health audit]] yet (published after the September audit, or a different slug).', '']
    out += [f'- `{s}`: {cell(str(title.get(s, "")))}' for s in missing]
    out += ['', f'Blog source: `{blog_rel}`.', '', '## Related', '', '- [[Claim registry]] · [[Entity fact sheet]] · [[Blog health audit]]', '']
    open(REPORT, 'w', encoding='utf-8').write('\n'.join(out))


if __name__ == '__main__':
    sys.exit(main())
