# Internal Links, Crawlers and the Publish Gate

**What this page is for:** The technical rules that decide whether a published quotr.ai page can be found, understood and cited: the internal-link graph, forward-link debt, sitemap discipline, which AI crawlers matter for visibility (and which only for training), llms.txt, and the blocking checklist before and after any page goes live.

**Last updated:** 2026-11-30

**Sources:** GEO OS notes on the internal link graph, crawler reference and publishing gate; [Google: crawlable links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable); [Google: sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap); [Google: AI features](https://developers.google.com/search/docs/appearance/ai-features); [OpenAI crawlers](https://developers.openai.com/api/docs/bots); [Anthropic crawlers](https://privacy.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler); [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers); [Google common crawlers](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers).

---

## 1. The internal-link graph

A sitemap tells crawlers which URLs exist. **Internal links tell crawlers and readers what those URLs mean.** These are different systems and the second must be built deliberately.

**Nodes:** pages · entities · topics · questions · funnel stages · product capabilities (takeoff, estimating, bidding, Service, Procurement).

| Edge type | Meaning |
|---|---|
| Topical relevance | These cover related ground |
| Prerequisite | A must be understood before B |
| Journey progression | A reader at A moves next to B |
| Current hyperlink | A link that exists today |

**The gap between where links *should* be (first three) and where they *are* (fourth) is the work queue.**

### Every publish generates

1. Outbound links to established pages
2. A link to its parent or pillar
3. A link to the next decision or product page
4. **Tasks to add inbound contextual links from existing pages** (the one that gets skipped)
5. Descriptive, natural anchor text
6. An orphan warning if no inbound link lands within a set grace period; that warning should **block the next publish**, not sit in a dashboard

### Rules

- **Every important indexable page needs at least one crawlable contextual inbound link.** The floor, not the target.
- **No universal link count.** Google says there is no ideal number; "5 internal links per article" produces five forced links.
- **Real `<a href>`**, not JavaScript click handlers.
- **Descriptive anchors.** "Click here" and bare URLs waste the relevance signal.
- **Vary anchors.** Identical anchors to one target across many pages read as templated.

### Forward-link debt

A page that links to one not yet published ships a 404 on day one. Two acceptable strategies: **publish together** (target is close behind in the queue), or **strip and restore** (publish without the link; a task restores it when the target is live). Unacceptable: shipping live forward links and hoping. Every draft carries a link inventory marking each link live or forward.

---

## 2. Sitemap discipline

- Canonical, indexable, 200-status URLs only (no redirects, no errors)
- `lastmod` changes **only after substantive change**. Touching it on trivial edits trains crawlers to ignore it, which costs you exactly when a real refresh needs to be noticed.

### Monitoring

| Check | Frequency |
|---|---|
| Orphan pages (no inbound contextual link) | Weekly |
| Broken internal links | Weekly |
| Pages with open inbound-link tasks | Weekly |
| Forward links still resolving to 404 | On publish + weekly |
| Anchor-text distribution per target | Monthly |
| Sitemap vs index coverage divergence | Monthly |

---

## 3. Search crawlers vs training crawlers

**Search permission and training permission are separate levers.** The common mistake runs in the expensive direction: allowing training bots and forgetting search bots.

| System | Search / retrieval crawler (decides visibility) | Training control (does not) |
|---|---|---|
| Google AI Overviews / AI Mode | **Googlebot** and the normal Search index | `Google-Extended` (Gemini training and grounding in Gemini apps) |
| ChatGPT search | **OAI-SearchBot** (plus user-triggered ChatGPT-User) | `GPTBot` |
| Perplexity | **PerplexityBot** (plus Perplexity-User) | Its search crawler is documented as not used for foundation-model training |
| Claude | **Claude-SearchBot**, plus user-directed **Claude-User** | `ClaudeBot` |
| Microsoft Copilot | **Bingbot** | — |

Google states that Google-Extended "does not impact a site's inclusion in Google Search nor is it used as a ranking signal in Google Search". Allowing Google-Extended while forgetting Googlebot optimises the wrong thing entirely.

### Audit checklist (any site)

1. Is there a global `Allow: /` with no `Disallow`? Then everything is permitted, even if the file looks confusing.
2. **Name the search crawlers explicitly** (OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot). It costs nothing and protects against a future `Disallow` taking them out.
3. Is anything blocked that shouldn't be? A `Disallow` aimed at training that also catches a search crawler is a silent, total loss on that engine.
4. Does anyone believe allowing Google-Extended helps Search? Correct it.
5. Is Bing covered? It feeds Copilot and is often forgotten.
6. **Check the CDN/WAF, not just robots.txt.** A bot-blocking or bot-trap setting at the CDN can override a permissive robots.txt. For Quotr this is the open question: robots.txt allows all, but Cloudflare's AI Labyrinth is on and "Block AI bots" is unconfirmed ([../02-current-state/website-audit.md](../02-current-state/website-audit.md)).

### Report crawler hits in two groups

Crawler hits are the earliest signal that new content is being seen; they move before impressions. But only one group predicts citation.

- **Visibility signals:** OAI-SearchBot · ChatGPT-User · Claude-SearchBot · Claude-User · PerplexityBot · Googlebot · Bingbot
- **Training signals:** GPTBot · ClaudeBot · Google-Extended · CCBot

Reported as one number, you get a chart that rises while visibility does nothing. Log commands: [../07-measurement/tracking-setup.md](../07-measurement/tracking-setup.md).

**Volatility: high.** Crawler names and purposes change without notice. Re-verify against vendor docs quarterly; date every statement about crawler behaviour.

---

## 4. llms.txt and AI-specific schema

Keep llms.txt: cheap, and it may help developer tools. **Do not present it as a ranking lever.** Google says no special AI file or schema is required for its AI features. Keep it *accurate*, though: an llms.txt carrying retired pricing (as Quotr's does) actively feeds wrong facts to any tool that reads it.

What actually matters: server-rendered text, crawlability, canonical URLs, internal links, accurate visible structured data.

**FAQ markup:** Google deprecated FAQ rich results on 2026-05-07 and removed the documentation in June 2026. Keep writing FAQ *content* (self-contained answers are what passage retrieval wants) but never present the markup as a reason a page will perform. Schema rules for Quotr page types: [../06-playbooks/schema-markup-kit.md](../06-playbooks/schema-markup-kit.md).

---

## 5. The publish gate (all blocking)

A page that 404s can't be cited by anything. Google's guidance for AI experiences is that the fundamentals gate everything: HTTP 200, crawlable, indexable, useful non-commodity content. These checks **stop** the publish; they are not warnings.

- [ ] Target URL path exists and the page returns 200
- [ ] Crawlable and indexable (no stray `noindex`, not blocked in robots.txt or at the CDN)
- [ ] Server-rendered text present, **not** a client-side shell
- [ ] Every internal link resolves; forward links declared and stripped
- [ ] Canonical set correctly (points to itself)
- [ ] Structured data matches visible content
- [ ] **No claim contradicts another live quotr.ai page**

The last check catches entity inconsistency, and for Quotr it is the most important: HQ, founding year, funding, factory count and pricing currently disagree across pages. Treat it as a first-class output: content issue → technical issue → entity inconsistency → citation risk → required fix.

## 6. "Ready for AI search" (post-launch check)

- [ ] The live URL loads and its canonical points to itself
- [ ] The URL is in sitemap.xml with the correct `lastmod`
- [ ] Search crawlers are allowed (robots.txt **and** CDN)
- [ ] The H1 and the answer paragraph match the approved version word for word
- [ ] Tables display correctly on mobile
- [ ] Inbound-link tasks are created and assigned
- [ ] The target prompt cluster has a baseline recorded, and the hypothesis is written down

---

## Related pages

- [article-pipeline.md](article-pipeline.md) stage 9: where these steps sit
- [../02-current-state/website-audit.md](../02-current-state/website-audit.md): quotr.ai's crawler access, sitemaps and llms.txt today
- [../01-geo-fundamentals/how-ai-engines-choose-sources.md](../01-geo-fundamentals/how-ai-engines-choose-sources.md): how each engine retrieves
- [../07-measurement/tracking-setup.md](../07-measurement/tracking-setup.md): crawler log checks
