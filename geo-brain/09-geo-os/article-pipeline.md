# Article Pipeline: From Buyer Question to Linked, Measured Page

**What this page is for:** The 11-stage flow for producing one quotr.ai page (article, cost guide, comparison, data report) under the GEO OS. Each stage has an input, an output record, and in three places a gate that can send work backwards. Use it as the manual process today and as the spec if any stage is automated later: same stages, same records, same gates, only the executor changes.

**Last updated:** 2026-11-30

**Sources:** GEO OS design notes (pipeline stages 1–11, article runbook); [Google: Search Console bulk data export](https://support.google.com/webmasters/answer/12918484); [Google: Search Analytics API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query); [Google: AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); [Google: using generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content).

---

## The shape

```text
Pre-flight ─► 1 Pick question ─► 2 Fan out ─► 3 Research ─► 4 GAIN GATE ─┬─FAIL─► back to 1
                                                                          └─PASS─► 5 Brief ─► 6 Write
6 Write ─► 7 VERIFY ─┬─revise─► 6        8 HUMAN GATE ─┬─reject─► 5
                     └─pass───► 8                       └─approve─► 9 Publish + links ─► 10 Measure ─► 11 Refresh ─► 3
```

### Time budget

| Stage | First page | After ~10 |
|---|---|---|
| 1 Pick the question | 30 min | 10 min |
| 2 Fan out | 20 min | 10 min |
| 3 Research | **2–4 h** | 1–2 h |
| 4 Gain gate | 15 min | 5 min |
| 5 Brief | 30 min | 15 min |
| 6 Write | 45 min | 30 min |
| 7 Verify | 30 min | 15 min |
| 8 Human gate | 15–60 min | 15–30 min |
| 9 Publish | 30 min | 15 min |
| **Total** | **6–9 h** | **3–4 h** |

Research should dominate. If writing takes longer than research, the evidence was too thin and the writer is inventing connective tissue.

**Cap:** no more than 3–4 new pages a day, even with spare capacity.

---

## Pre-flight (once, not per page)

Do not start stage 1 until all five exist:

- [ ] **Persona profiles as structured objects**, not paragraphs ([claim-ledger-and-records.md](claim-ledger-and-records.md) §1; source: [../00-quotr/audiences-and-personas.md](../00-quotr/audiences-and-personas.md))
- [ ] **Claim registry seeded**: every Quotr fact with an exact sentence from a live quotr.ai page or a Quotr sign-off ([../00-quotr/entity-fact-sheet.md](../00-quotr/entity-fact-sheet.md)); open contradictions settled first
- [ ] **Prohibited-claims list** (TO CONFIRM items, risky claims)
- [ ] **Site inventory**: crawl, sitemap, existing pages, current internal links ([../02-current-state/website-audit.md](../02-current-state/website-audit.md))
- [ ] **A publish path that exists**, returns 200, is in the sitemap and has an index page

The last one is the most common blocker and is usually discovered at stage 9.

**Baseline first:** run the target prompt cluster across engines *before* the page exists. Without a before there is no lift, only a number.

---

## Stage 1: Pick the question (opportunity router)

**Input:** Search Console, Bing Webmaster Tools, sales and support questions, demo objections, the fact sheet, prior engine observations, site inventory. **Output:** a decision, not a topic.

For production use, prefer the Search Console **bulk export** over the API: the API may return only top rows, which silently biases scoring toward what you already rank for.

### Score (0–10 each)

```text
O = 0.20·D + 0.20·I + 0.15·B + 0.15·G + 0.10·A + 0.10·F + 0.10·L − C
```

| Term | Meaning |
|---|---|
| **D** Demand | Real queries and real buyer questions, evidenced |
| **I** Persona fit | The asker matches a defined Quotr persona |
| **B** Business value | Proximity to revenue (software seats, Service, Procurement) |
| **G** Information gap | How badly current results answer it |
| **A** Authority | Do we have the evidence and standing to answer |
| **F** Freshness need | Is the current best answer decaying |
| **L** Link value | Does it strengthen a topic cluster on quotr.ai |
| **C** Cannibalisation / factual risk | Subtracted |

Weights are a starting hypothesis; tune them against outcomes.

### Choose exactly one action

| Action | When |
|---|---|
| **Create** | Genuine gap, evidence available, no near-duplicate |
| **Expand** | An existing page nearly answers it |
| **Refresh** | An existing page answered it and has decayed |
| **Merge** | Two or more pages compete for the intent |
| **Do nothing** | Demand is real but we have nothing to add |

Before "create", name the closest existing quotr.ai page and say why expanding it is worse. If you can't, choose expand. With 96 blog posts, 55 glossary terms and 23 trade pages already live, **expand/refresh/merge should win more often than create.** "Do nothing" is a healthy outcome; a router that only creates is how you get 400 overlapping articles.

---

## Stage 2: Fan out

Expand the seed question across nine branches: definitions · evaluation criteria · alternatives and comparisons · implementation steps · constraints, risks, failure modes · costs, timelines, resources · recent changes · role-specific objections · geographic or regulatory differences.

For each sub-question: which branch, does the target reader really ask it (drop those they don't), and disposition **SECTION / SEPARATE page / NEITHER**. Default to SECTION and justify every SEPARATE. Mark REQUIRED coverage: sub-questions whose absence makes the page incomplete for a buyer.

Output is a research map, not a content plan.

---

## Stage 3: Research to evidence

The output is evidence, not links. Every claim is captured as a claim record ([claim-ledger-and-records.md](claim-ledger-and-records.md) §2) with the exact source sentence.

### Source hierarchy

1. Official and primary (manufacturer spec sheets, government tariff schedules, Quotr's own live pages for Quotr facts)
2. Standards, regulations, original research (building codes, census/BLS data)
3. Reputable expert analysis
4. Industry publications
5. Forums and user content (Reddit, contractor forums): **only for experience and sentiment, never for fact**

Citing tier 4–5 for a fact where a tier 1–2 source exists is a research failure.

### Rules

- Copy one whole sentence from body text exactly (roughly 20–300 characters). Never stitch, trim or tidy. A summary is not a quote; fetch the page again.
- Save a copy of every source at retrieval. Sources change and vanish; the exact-quote rule is unenforceable without it.
- Keep contradictions, grouped, both sides.
- Every numeric claim carries unit, period and basis.
- Report sub-questions with no acceptable source as **gaps**. Twelve solid claims and four named gaps beat forty claims of mixed provenance.

**Gaps are not failures.** A question buyers ask that nobody answers well is the definition of an information-gain opportunity. For Quotr this is where factory-direct prices, tariffs and landed costs, and multifamily/rebuild cost benchmarks live ([../03-market/white-space.md](../03-market/white-space.md)).

Research is the one place for parallel work: one researcher per branch goes deeper than one researcher across nine.

---

## Stage 4: Information-gain gate

Answer in one sentence what this page gives a reader who has already opened the top three results. Identify those three results and state, for each, what this page has that it lacks. Name at least one gain asset (list in [principles-and-gates.md](principles-and-gates.md) §2).

**PASS** → brief. **FAIL** → back to stage 1, naming the evidence that would unblock it and which stage should supply it.

**Quotr example (illustrative).** "How much does it cost to source cabinets factory-direct for a multifamily build?" passes only if the page carries Quotr's own landed-cost breakdown (unit price, freight, duty, lead time) from real projects, where public sources give a single undifferentiated range. Without that data it fails, however well written.

---

## Stage 5: Brief (the contract)

The brief is everything the writer may know, and nothing else:

| Field | Notes |
|---|---|
| Persona profile | The structured object |
| Primary question | Phrased as the buyer would type it |
| Intent | informational · evaluative · transactional |
| Coverage requirements | REQUIRED fan-out sub-questions, in order |
| Approved claim IDs | The writer's entire factual universe. Each one included is one you vouch for |
| Gain asset | What it is and which section carries it |
| Section plan | Heading (as a buyer's question) + purpose + claim IDs |
| Required internal destinations | Pillar, next decision page, product page |
| Voice profile, prohibited claims | From the style guide and fact sheet |
| Conversion path | CTA matched to funnel stage: a learn-stage piece does not ask for a demo |
| Risk tier | green · yellow · red, by content not deadline |
| Slug | Lowercase, hyphenated, under 70 characters, confirmed free |

Most bad pages trace to a vague brief, not a weak writer.

---

## Stage 6: Write (one writer, no web access)

One writer, not a swarm: several writers produce inconsistent voice and multiply unsupported claims. If a fact is not in the approved claims, it goes in an "unsupported requests" list and the writer writes around it.

### Every section uses this pattern

1. **Direct answer**: 40–75 words, self-contained, quotable with no context
2. **Evidence**, with claim IDs
3. **Conditions and limits**: when this does not hold
4. **Example**: concrete, specific
5. **Practical implication**: what the reader does differently

**Headings** are the question a buyer would type: "How long does a drywall takeoff take by hand?", not "Timing considerations".

**Isolation test:** paste each section into a blank document. If it isn't a complete, useful answer alone, rewrite it. Engines cite passages, not pages.

### Structure is machine-facing; texture is human-facing

Optimising only for extraction yields short uniform blocks and flat declaratives, which is the stylometric signature of machine text (lower perplexity, uniform sentence length, few hedges).

| Layer | Rules |
|---|---|
| Structure | Question headings · direct-answer openings · self-contained sections · tables for anything comparative · FAQ of 6–8 self-contained answers |
| Texture | Vary sentence length · hedge only where evidence is genuinely partial · take a position, including where common advice is wrong or where Quotr is the wrong answer · concrete first-hand detail · verbs over nominalisations |

Banned: "moreover", "furthermore", "it is important to note", "in today's landscape", "delve", "leverage", "unlock", "game-changer", "navigate the complexities". Avoid the reflexive three-item list.

**Include one sentence a competitor would not publish**, and name it as the *displacement sentence*: one sentence that could not have been produced by paraphrasing existing sources. If none exists, the page has no reason to exist.

### Numbers

Every number carries unit, period and basis. "50+" is not citable; "50+ audited manufacturers in Foshan and Guangdong, per Quotr's /procurement/ page as of September 2026" is. (That figure also shows why the claim registry matters: other Quotr pages say "220+ vetted factories", so the fact sheet marks factory count Low confidence and it must not be published until Quotr picks one wording.)

### Charts: the pairing rule

A chart is not citable; a table is. Models cite text, and data drawn as pixels is invisible to retrieval. **Every chart ships with its data in a table or prose.** Propose a chart only when the data is first-party or newly derived, a *shape* is the argument (peak, curve, divergence), every value traces to a claim, and 3–5 values would not be clearer as a table. If a source published a shape but not values, annotate it; never plot it. No dual-axis charts. Alt text states the finding, not "a bar chart". Captions carry source, sample size and date.

### Also produce

Title, meta description, FAQ (6–8), internal links (anchor text, marked live or forward), gain-asset location, displacement sentence.

House rules for Quotr naming, tone and examples: [../06-playbooks/geo-writing-style-guide.md](../06-playbooks/geo-writing-style-guide.md).

---

## Stage 7: Verify

Mechanical checks, then an independent auditor, then a verdict (pass / revise / reject). Full checklist in [principles-and-gates.md](principles-and-gates.md) §3. Add the style checks: every H2 passes the isolation test, sections open with an answer rather than a wind-up, sentence length varies, a position is taken, no banned connectives. The auditor is adversarial: a pass it wasn't confident in is worse than a revise.

---

## Stage 8: Human gate

By risk tier ([principles-and-gates.md](principles-and-gates.md) §4). Roughly 15 min green, 30 min yellow, 60 min red. Log every edit with its stage of origin.

---

## Stage 9: Publish (six operations)

1. Outbound contextual links to established pages
2. A link to the parent or pillar page
3. A link to the next decision or product page
4. **Inbound-link tasks: contextual links from existing pages back to this one** (the step that gets skipped, and the one that decides whether the page is orphaned)
5. Metadata, schema, canonical
6. Sitemap entry (canonical, indexable, 200 only)

Forward links to unpublished pages: publish together, or strip them and add a task to restore them. Never ship live links to pages that don't exist. The blocking pre-publish checks are in [links-crawlers-and-publish-gate.md](links-crawlers-and-publish-gate.md).

---

## Stage 10: Measure

Add the page's target prompts to a frozen cluster, with a hypothesis, and re-measure at **+14, +30 and +60 days**. Method: [measurement-loop.md](measurement-loop.md).

## Stage 11: Refresh

Fires on events, not a calendar: source changed · claim expired · contradiction appeared · product or pricing changed · impressions decayed · citation share fell · outbound source died · page orphaned. Then: new claim version → find dependent sections → regenerate only those → re-verify → risk gate → versioned diff → update `dateModified` and sitemap `lastmod` → **re-run the engine prompts**. A refresh that is never re-tested is a guess.

---

## Where it stops, and what to do

| Stops at | Meaning | Do this |
|---|---|---|
| Stage 1, action ≠ create | A page already covers it | Expand, refresh or merge instead |
| Stage 3, gaps everywhere | No credible sources | Drop it, or make the gap the gain asset (needs Quotr data) |
| **Stage 4, FAIL** | Nothing original to say | Back to the router. Do **not** write it anyway |
| Stage 7, reject | Claims unsupported | Back to stage 3: the evidence was thin |
| Stage 8, reject | Judgement problem | Back to stage 5: the brief was wrong |
| Stage 9, no path | Nowhere to publish | Pre-flight was skipped |

---

## Related pages

- [stage-prompts.md](stage-prompts.md): copy-paste prompts for each stage
- [claim-ledger-and-records.md](claim-ledger-and-records.md): the records each stage produces
- [../06-playbooks/templates/cost-guide.md](../06-playbooks/templates/cost-guide.md), [../06-playbooks/templates/original-research-report.md](../06-playbooks/templates/original-research-report.md): templates that fit this flow
- [../05-content-strategy/optimize-vs-create.md](../05-content-strategy/optimize-vs-create.md): the router's create-vs-fix decision at site level
