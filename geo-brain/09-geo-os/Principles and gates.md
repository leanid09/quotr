---
type: guide
description: "The non-negotiable rules for any person or AI tool touching Quotr GEO content, the two gates every page must pass, how risk decides human review, and five widely held GEO beliefs that are wrong."
last_verified: 2026-11-30
---
# Principles and Gates

> [!abstract] What this page is for
> The non-negotiable rules for any person or AI tool touching Quotr GEO content, the two gates every page must pass, how risk decides human review, and five widely held GEO beliefs that are wrong. A violation of a rule here is a build failure, not a style note.

> [!info]- Sources
> GEO OS design notes (principles, corrections, risk tiers); [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features); [Google: AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide); [Google: using generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content); [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies); [Google: creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content); [Google: crawlable links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable); [Google: build a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

---

## 1. The 23 rules

### Evidence

1. **Every material factual sentence maps to a claim.** No free-form assertion survives verification.
2. **The quoted source passage must be an exact substring of the source.** Not a paraphrase, not a tidy-up. This is mechanically checkable and it is the load-bearing rule of the whole system.
3. **Every claim carries a retrieval date and the source's publication date.** A claim without dates cannot be aged.
4. **Every claim carries scope and qualifiers.** "Quotr cuts material costs in half" is not a claim. "Quotr reports a Saratoga, CA project (Myren Dr) at $97,000 against a $187K–$218K Bay Area market price" is the shape of one (Medium confidence in the fact sheet: always attribute as "Quotr reports").
5. **Contradictions are kept, not silently resolved.** Conflicting claims form a contradiction group and go to a person. (Quotr's fact sheet already does this: the 31-row contradiction register.)
6. **No claim, no sentence.**

### Writing

7. **The writer does not browse.** It writes only from the approved evidence and the fact sheet. A writer with live search quietly swaps the best source for the easiest one.
8. **The writer outputs sections**, each referencing its claim IDs, never a wall of prose.
9. **No invented experience, customer, quote, statistic or byline. Ever.**
10. **The prohibited-claims list is enforced.** Some things are true and still may not be said (for Quotr: anything marked TO CONFIRM).

### Gates

11. **The information-gain gate can refuse to write.** A nicer rewrite of existing pages is a net negative: it uses a slot, dilutes the domain and earns nothing.
12. **The auditor is separate from the writer, may return sections, and may not rewrite them.** An auditor that edits stops being a check.
13. **Risk tier decides human involvement**, not convenience or deadline.

### Publishing

14. **Every indexable page gets at least one crawlable contextual inbound link.** Publishing without inbound-link tasks creates orphans.
15. **Real `<a href>` links**, not JavaScript click handlers.
16. **The sitemap lists only canonical, indexable, 200-status URLs.** `lastmod` changes only after substantive change.
17. **Structured data must match visible content.** Divergence is a spam signal, not a trick.
18. **Real author or reviewer identity.** Where readers would reasonably care how content was made, say so.

### Measurement

19. **Never let one failed engine test rewrite a page.** Outputs are stochastic; act on patterns across repeated runs.
20. **Track citation selection and citation absorption separately.** They fail for different reasons.
21. **Report pipeline stages, not aggregate lift.**

### Refresh

22. **A changed claim propagates to every dependent sentence.** Claim → page version → section → sentence must be traceable both ways.
23. **A refresh regenerates only affected sections**, then re-runs verification and the risk gate. A refresh is a publish, with the same standards.

---

## 2. Gate A: information gain

Before writing, answer in one sentence: **what does this page give a reader who has already opened the current top results?**

At least one gain asset is required:

- Proprietary dataset or benchmark (Quotr: project and factory-price data)
- First-hand workflow with real examples
- Customer or subject-expert interview (an estimator, a GC, a supplier)
- Original comparison against explicitly stated criteria
- Calculator, template, checklist or decision tree
- Counterexample or failure analysis
- Newly verified data
- Synthesis that resolves disagreement between sources
- The conditions under which common advice fails

**Not acceptable** (these are the ones that get smuggled through): "clearer explanation", "our take", "more comprehensive", "better structured", "written for our audience", "more up to date" (unless you can name what changed).

**The observed version (preferred once tracking runs on several engines).** Replace the abstract question with an empirical one:

1. Which prompts in this cluster do we currently lose? *(from observation)*
2. What are engines citing instead, and what job does that source do for the model? *(from the citation gap map)*
3. What claim, data, table or framework do those sources not have?
4. Can Quotr uniquely supply it from first-party evidence?
5. Can a third party independently verify it?
6. If we supplied it, would a model have reason to prefer us?

FAIL returns the topic to the router with a reason and the evidence that would unblock it. It does not proceed with a note attached. This gate is also a risk control: Google warns that mass-produced pages adding little value can count as scaled content abuse.

> The most common real-world failure is this gate passing when it should not, because someone wanted the slot filled. That is how a domain gets diluted, one reasonable-seeming exception at a time.

---

## 3. Gate B: verification

**Mechanical checks first** (cheap, unambiguous):

- Every material sentence maps to a claim ID
- Each claim's quoted passage exists verbatim in the saved source copy
- Numbers, dates, units and names match the source
- Every number carries unit, period and basis ("$0.25 per sq ft, Quotr Service price, as of Sept 2026", not "$0.25")
- External links resolve
- Structured data matches visible content
- No near-duplicate page already exists on quotr.ai

**Then an independent reviewer (model or person) checks judgement:**

- No contradiction with the fact sheet
- No outdated source where newer evidence exists
- Claims carry their qualifiers
- Required fan-out coverage is answered
- No invented experience, customer or author; no confidential information
- The gain asset is actually in the text, not only named in the brief
- **Commercial-bias check:** for every derived figure ask "if this were wrong, who benefits?" Flag every error that runs in Quotr's favour (a floor price shown as a typical price, a best-case saving shown as average). Scrutinise figures supporting the sale as hard as those against it. True-but-inflating errors pass a pure truth check, so this check must be explicit.

Verdicts: **pass** (to human review), **revise** (specific sections returned with findings), **reject** (evidence cannot support the page; back to research).

---

## 4. Risk tiers and human review

| Tier | Quotr example | Policy |
|---|---|---|
| **Green** | Glossary entry or how-to built only from already-approved facts | Publish after automated gates; sample-review periodically (only once earned, see below) |
| **Yellow** | "Quotr.ai vs STACK", alternatives pages, new external statistics, cost benchmarks, market claims | A person reviews every material claim and the gain asset |
| **Red** | Tariff and import-duty rules, contract/legal terms, financial claims (funding, savings guarantees), safety | A qualified person approves every material assertion |

Tier is set in the brief and the writer cannot downgrade it.

**Always needs a person, at any tier:** the original insight, first-person experience, customer claims, strong recommendations, material comparisons, reputation-sensitive claims. If these are wrong they damage trust, not just accuracy. A wrong date is an erratum; a fabricated customer outcome is a different category of failure.

**Earning the right to automate.** For the first 30–50 pages, a person approves every publication and **every edit is logged as evaluation data**: what changed, why, and which stage caused it. A category moves to green only when that log shows no material corrections across a real sample. "The queue is long" is not evidence of reliability.

**Give the reviewer a review surface, not a document:** the draft section by section, each claim inline with its exact source passage, the verification report with failures highlighted, the gain asset stated, the internal-link plan (including forward links), and for refreshes a diff plus the claim that triggered it. The reviewer checks claims and judgement, not commas. Measure reviewers on **material corrections caught per 100 pages, by stage of origin**, not throughput.

---

## 5. What the GEO category gets wrong

| Belief | Reality | Consequence for Quotr |
|---|---|---|
| "Add it to the sitemap and the page is integrated." | A sitemap is a crawl hint. It connects nothing. Internal links give a page context. | Every publish creates inbound-link tasks from existing quotr.ai pages. See [[Links, crawlers and publish gate]]. |
| "Publish the right things and you train ChatGPT to recommend you." | Nobody outside the labs updates model weights. Two things are real: propagating changed claims through your own pages, and black-box optimisation by observation. | Sell and report "where in the funnel we win and lose", never "we trained the models". |
| "Allowing GPTBot and ClaudeBot makes us visible in AI answers." | Those are **training** crawlers. Search visibility depends on OAI-SearchBot, Claude-SearchBot, PerplexityBot, Googlebot and Bingbot. Google-Extended "does not impact a site's inclusion in Google Search". | Audit robots.txt and Cloudflare for the search crawlers specifically. |
| "Query fan-out shows sub-queries, so build a page per sub-query." | Google confirms AI features use fan-out *and* warns against a page per query variation. Fan-out is a research instrument, not a content plan. | Default every fan-out branch to a *section*; justify every separate page. |
| (Oversold) "llms.txt and AI-specific schema are ranking levers." | Google says no special AI file or schema is needed for its AI features. llms.txt is cheap and may help developer tools. | Keep llms.txt accurate (it currently carries retired pricing) but never sell it internally as a lever. |

### The honest limit

A 2026 survey of 45 studies describes generative-engine visibility as a partially observable, stochastic, multi-stage process (search activation, crawling, indexing, retrieval, reranking, context allocation, citation, prominence, factual absorption, fidelity, user behaviour) and found **no technique yet shown to give stable, longitudinal, cross-platform causal improvement**. Much of the circulating GEO statistics base is vendor-published with undisclosed methods. **Trust the direction; distrust the decimals.** This is a reason to measure the pipeline, not to skip the work.

---

## Related pages

- [[Article pipeline]]: where each rule and gate sits in the flow
- [[Measurement loop]]: rules 19–21 in practice
- [[Myths and risks]]: tactic-level myths with evidence
- [[Entity fact sheet]]: Quotr's canonical claims
