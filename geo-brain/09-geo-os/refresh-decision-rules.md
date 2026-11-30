# Refresh Decision Rules

**What this page is for:** A conservative, data-driven method for deciding what to do with each published quotr.ai page: leave it alone, fix the snippet, refresh, consolidate, rewrite, fix technically, prune or wait. Changing a page that already works is a risk, so every change must be backed by a number. No data support, no change.

**Last updated:** 2026-11-30

**Sources:** GEO OS content-refresh playbook (CMS-specific steps removed). Complements Quotr's [page-refresh-checklist.md](../06-playbooks/page-refresh-checklist.md), which covers *how* to upgrade a page; this page covers *which action* each page gets.

---

## 1. Inputs each cycle

| Input | Period |
|---|---|
| Search Console Performance → Pages | Last 28 days **and** previous 28 (or 3 months vs prior 3) |
| Search Console Page × Query | Last 3 months |
| Search Console Page indexing export (with per-reason URL lists) | Current |
| Bing Webmaster Search Performance → Pages & Keywords | Last 3 months |
| Bing Webmaster **AI Performance** → Pages + Grounding Queries | Last 3 months |
| AI-visibility observations for the page's prompt cluster | Latest rounds |
| Refresh log: each page's published and last-updated dates, prior decisions | All |

**Missing input = "no signal", never "zero".** State what was missing.

Join every page to the data by URL (lowercase, strip `www`, query strings and trailing slash). Compute: age in days, days since update, clicks/impressions/CTR/position for both periods with % change, Bing clicks/impressions, AI citations, grounding queries citing it, top 10 queries, index status. List separately any URL in the data with no matching live page (old, redirected or 404).

---

## 2. Hard filters (apply first)

1. **Too young:** published < 42 days ago **or** updated < 42 days ago → **WAIT**. Exception: technical breakage (404, redirect loop, accidental noindex).
2. **Not enough data:** < 30 combined Google + Bing impressions in 90 days → mark `low_data`. Recommend changes only on content quality, freshness or indexing, never on performance trends, and say so.
3. **Recently refreshed:** updated within 28 days → **WAIT**. Let the last change be measured.

---

## 3. One primary action per page

Small sites have small numbers: use thresholds **relative to the site** (percentiles across the page set) as well as the absolute floors, and say which you used.

| Action | Trigger (with data) | What it means |
|---|---|---|
| **PROTECT** | Top 20% of pages by clicks **and** clicks stable or growing (≥ −15%); **or** cited by Bing AI ≥ 3 times in 90 days with stable position | Don't edit content. Only fix broken links and add internal links *to* it |
| **QUICK WIN: SNIPPET** | Position ≤ 10 and CTR < 50% of expected (pos 1 ≈ 25%, 2 ≈ 15%, 3 ≈ 10%, 4–5 ≈ 6%, 6–10 ≈ 3%) | Rewrite title tag and meta description only |
| **REFRESH: STRIKING DISTANCE** | Average position 5–20 on Google or Bing for queries with meaningful impressions (top 25% for the site, minimum 20) | Targeted additions so the page answers those exact queries |
| **REFRESH: AI GAP** | Ranks/gets impressions for a topic but 0 Bing AI citations; **or** grounding queries on the topic cite competitors or other pages, not this one; **or** the page's prompt cluster shows retrieved-not-cited | Restructure for citation: answer-first blocks, definitions, sourced stats, FAQ, tables |
| **REFRESH: DECAY** | Clicks or impressions down ≥ 30% vs previous period, with previous period ≥ 50 impressions | Find what changed (lost queries, stale facts, newer competitor content) and update |
| **REFRESH: STALE** | Outdated years, prices, plans, stats, features, regardless of performance | Update facts, keep structure. **Any page with retired Quotr pricing lands here immediately** |
| **CONSOLIDATE** | 2+ pages share a main query (each ≥ 20% of its impressions, or they swap positions) | Pick the stronger URL, merge the best unique parts of the other into it, 301 the loser. Never delete without a redirect |
| **REWRITE** | "Crawled – currently not indexed" 30+ days; **or** 90+ days old with near-zero impressions on both engines while the topic still matters | Substantial rewrite with a sharper angle and original proof |
| **TECH FIX** | 404, redirect chains, sitemap URLs that redirect, "Discovered – not indexed", canonical issues, broken internal links | Technical change, not content. Specify the exact fix |
| **PRUNE** (recommend only) | Off-topic for the buyer, no impressions in 180 days, no backlinks, can't be merged usefully | Recommend noindex or redirect to the closest relevant page. A person decides |
| **WAIT** | From the hard filters | Re-check next cycle |

**Tie-breaker:** TECH FIX > CONSOLIDATE > PROTECT > QUICK WIN > REFRESH (Striking → AI Gap → Decay → Stale) > REWRITE > PRUNE. Note secondary issues, but only one primary action.

---

## 4. Diagnose in context (every page not PROTECT or WAIT)

Read the page. Pinpoint **where** the problem is; never "improve content quality". For each fix give:

- **Location:** `<title>`, meta description, H1, intro paragraph, a named H2/H3, a specific sentence or stat, FAQ block, schema, internal links, image alt text
- **Current:** the current text (short quote)
- **Change:** the new text, drafted and ready to paste, in Quotr's voice
- **Why (data):** the exact metric, e.g. *"Query 'drywall takeoff cost': 410 impressions, position 11.2, 0 clicks; page has no section on it"*
- **Engine:** Google, Bing, Bing AI/Copilot, or all

### Fix patterns

1. **Query–content gap:** a query with impressions the page doesn't directly answer → add an H2 in the query's wording with a 40–60-word direct answer at the top.
2. **Answer-first:** main question answered in the first 2–3 sentences of the page and at the top of each key section; short, quotable, self-contained, with numbers.
3. **Grounding-query alignment:** for each Bing AI grounding query on the topic, one clean paragraph, list or table that answers it.
4. **Proof:** first-hand evidence (project numbers, process detail, named experience), only from the fact sheet or a verified source. Generic claims don't get cited.
5. **Freshness:** update stale facts and years; set the updated date only when substantive content changed.
6. **Structure:** comparison tables, step lists, 3–5 FAQs drawn from real query data, clear definitions.
7. **Internal links:** 2–4 links out to newer relevant pages and the relevant product page; 2–3 existing pages that should link *in*, with anchor text.
8. **Snippet:** title ≤ 60 characters with the main query near the start; meta description ≤ 155 characters that promises the specific answer.
9. **Schema:** keep existing types; update `dateModified` when the updated date changes; flag broken JSON-LD.

---

## 5. Guardrails

- Stage changes as drafts. **A person reviews and publishes.**
- **At most 1 refreshed page per day** (snippet-only fixes count as half). TECH FIX items are reported, not edited.
- Never change the slug, published date, images or author.
- **Never remove a section that ranks for a query with impressions or is cited by an AI engine.** Add around it.
- Don't just bump the updated date.
- Never invent stats, client names or results. Write `[NEEDS DATA: …]` and leave that field unchanged.
- CONSOLIDATE, REWRITE and PRUNE are report-only: nothing is deleted, archived or redirected without a person.
- If page bodies are generated from source drafts elsewhere, edit the source draft, not the live page, or the next push overwrites the fix.

---

## 6. Prioritise

```text
priority = (opportunity × confidence) / effort       each 1–5
```

- **Opportunity:** impressions at stake, closeness to page 1, buying intent
- **Confidence:** data strength (Google and Bing agree = higher; `low_data` = max 2)
- **Effort:** snippet 1 · section addition 2 · multi-section 3 · consolidate 4 · rewrite 5

---

## 7. Output per cycle

1. **Summary** (≤ 10 lines): counts per action, top 5 opportunities, site-wide issues, missing data.
2. **Decision table:** Title | URL | Age | GSC clicks (Δ%) | GSC impressions (Δ%) | Avg position | Bing impressions | AI citations | Action | Priority | Reason.
3. **Action cards**, in priority order:

```text
### [#] <Title> — <ACTION>
Key data: 3–5 numbers that drove the decision
Main queries: query — impressions, position
Changes: field → old → new (why)
Internal links: add out → […], add in ← [page + anchor]
Don't touch: …
Re-check on <date + 28 days>: metric + target
```

4. **14-day schedule** within the daily limit.

**Final check:** does every change cite a real number? Are PROTECT pages and AI-cited sections untouched? Anything invented? Replace with `[NEEDS DATA]`.

---

## Related pages

- [../06-playbooks/page-refresh-checklist.md](../06-playbooks/page-refresh-checklist.md): the step-by-step upgrade once a page is chosen
- [../05-content-strategy/optimize-vs-create.md](../05-content-strategy/optimize-vs-create.md): Quotr's fact-fix sweep and page-by-page actions
- [measurement-loop.md](measurement-loop.md) §11: event-driven refresh triggers
- [../07-measurement/tracking-setup.md](../07-measurement/tracking-setup.md): Search Console and Bing Webmaster Tools setup
