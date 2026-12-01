---
type: log
description: 'Sentence-by-sentence fact audit of the first 10 Quotr blog posts (BP-01 to BP-10): 1,295 units, 405 factual claims, 63 verified, 334 problems.'
aliases:
- Sentence audit
last_verified: 2026-12-01
verify_every_days: 90
cssclasses:
- wide
---
# Sentence audit, December 2026 (BP-01 to BP-10)

> [!abstract] What this page is for
> The results of checking **every sentence** of Quotr's first 10 blog posts as a claim: body text, headings, list items, table rows, titles, alt text and the FAQ/schema text that AI engines read. Each post has its own note with every unit, its verdict, the evidence and a ready-to-paste fix.

> [!info]- Sources and method
> Posts: the blog source in the `Quotr-GEO-AEO` repository (`blog/src/content/blog/`, snapshot of Quotr-io/Quotr_Blog at c67ba75, 2026-11-30). Each post was split by script into numbered units (every sentence, heading, list item, table row, frontmatter text and schema string). Each unit was classed and judged against the [[Claim registry]], the saved live pages in `research_notes/source-snapshots/2026-12-01/` and primary web sources (BLS/AGC producer price tables, ABC, IRS, EPA, Grand View Research, event organisers). A coverage check confirmed one verdict per unit for all 10 posts. Five findings were independently re-checked against the primary source before publishing this page (ABC 349,000; AGC gypsum, lumber, ready-mix, copper and rebar rows; the markup maths). Raw data: `research_notes/sentence-audit-2026-12/`.

---

## The short version

- **Only 16% of the factual claims are verified.** Of 405 factual claims, 63 hold up (26 against an outside source, 38 against the claim registry). The rest are wrong, outdated, unsourced, misleading, or need Quotr to confirm.
- **334 problems: 43 high, 163 medium, 128 low.**
- **The cost posts are the riskiest.** BP-03 and BP-04 have material-price tables that don't match the government price data they imply. For example, BP-04 says drywall is up 7% and rebar up 9% year on year; BLS data via AGC shows −1.1% and +34.1%.
- **The product posts overstate Quotr.** BP-06 and BP-10 say material prices are "locked in during the takeoff session" from a "live factory-direct marketplace". Quotr Software actually prices from a cost database or zip-code averages. Procurement quotes take 3–5 days and cover only windows, doors, cabinetry, flooring and bath.
- **BP-06 gives a real customer invented numbers.** Its "representative example" names RL Electric and gives it bid volumes, pipeline and time savings that contradict RL Electric's own quote.
- **Rejected speed claims are still published:** "90% reduction", "85–90%", "70–80%" ([[CLM-064 Up to 80% and 90% faster|CLM-064]]).
- **Every post repeats the "based in San Francisco" boilerplate.** The HQ city is still undecided ([[CLM-044 Headquarters city|CLM-044]]).
- **What holds up:** event dates and venues, the RL Electric quote where used as written, published Quotr prices, the IRS payroll rates, and most definitions.

## Per post

| Post | Units | Factual claims | Verified | Problems | High | Medium | Low | Audit |
|---|---|---|---|---|---|---|---|---|
| [[BP-01 vanderbilt classroom\|BP-01]] Vanderbilt classroom | 38 | 20 | 2 | 19 | 1 | 6 | 12 | [[BP-01 sentence audit]] |
| [[BP-02 the takeoff to transaction gap\|BP-02]] Takeoff-to-Transaction Gap | 191 | 53 | 7 | 29 | 0 | 19 | 10 | [[BP-02 sentence audit]] |
| [[BP-03 construction cost trends 2026\|BP-03]] Cost trends 2026 | 104 | 34 | 5 | 29 | 6 | 18 | 5 | [[BP-03 sentence audit]] |
| [[BP-04 how to price construction job\|BP-04]] How to price a construction job | 242 | 100 | 8 | 88 | 10 | 60 | 18 | [[BP-04 sentence audit]] |
| [[BP-05 construction takeoff guide\|BP-05]] Takeoff guide | 136 | 13 | 7 | 6 | 0 | 4 | 2 | [[BP-05 sentence audit]] |
| [[BP-06 quotr vs traditional estimating\|BP-06]] Quotr vs traditional estimating | 146 | 68 | 9 | 70 | 24 | 40 | 6 | [[BP-06 sentence audit]] |
| [[BP-07 dallas build expo 2026 recap\|BP-07]] Dallas Build Expo recap | 124 | 37 | 11 | 26 | 0 | 5 | 21 | [[BP-07 sentence audit]] |
| [[BP-08 ai construction proposals takeoff to proposal\|BP-08]] AI proposals | 121 | 40 | 12 | 29 | 0 | 2 | 27 | [[BP-08 sentence audit]] |
| [[BP-09 re forge sf 2026 recap\|BP-09]] RE:Forge SF recap | 95 | 23 | 1 | 22 | 0 | 1 | 21 | [[BP-09 sentence audit]] |
| [[BP-10 construction estimating mistakes to avoid\|BP-10]] 12 estimating mistakes | 98 | 17 | 1 | 16 | 2 | 8 | 6 | [[BP-10 sentence audit]] |
| **Total** | **1,295** | **405** | **63** | **334** | **43** | **163** | **128** | |

"Problems" can exceed "factual claims" because opinion, advice and headings can also be misleading (for example, a heading that promises more than the product does).

## All verdicts

| Verdict | Units | Meaning |
|---|---|---|
| wrong | 32 | A source contradicts it |
| never-use | 8 | Rejected wording from the registry |
| outdated | 5 | Was true, no longer is |
| misleading | 80 | Defensible in isolation, but likely to mislead |
| unsupported | 102 | Factual, no source in the post, none found |
| blocked | 15 | States an undecided Quotr fact as settled |
| needs-quotr | 92 | Only Quotr can confirm (internal data, event details, unlisted features) |
| supported | 26 | Verified against an outside source |
| registry-ok | 38 | Matches the claim registry |
| n/a | 897 | Headings, links, opinion and advice with no problem |

## The 10 most serious problems

| # | Post | Problem | Fix |
|---|---|---|---|
| 1 | BP-06 | A "representative example" names **RL Electric** and gives it invented metrics (4 to 15 bids a month, $900K a month of pipeline, 5–6 h to under 1 h) that contradict its real quote (20 h to 1–2 h) | Delete the example, or use only the registered quote ([[CLM-018 RL Electric 20 hours to 1-2 hours\|CLM-018]]) |
| 2 | BP-04 | Material-price table: every year-on-year figure is off (drywall +7% vs −1.1%, rebar +9% vs +34.1%, lumber +12% vs +8.6%, ready-mix +5% vs +2.4%, roofing +8% vs +2.3%, copper +18% vs +23.9%) | Replace with the AGC/BLS table values and date them "Oct 2025 to Oct 2026" |
| 3 | BP-03 | Says ABC estimated **499,000** workers needed; the ABC page it links to says **349,000** (2026) | Correct the number in all three places |
| 4 | BP-03 | Copper wire "+22–36%" and input prices "running at 12.6%"; BLS data shows 2025 average +11.7%, and 12.6% was an annualized two-month rate (year on year 3.1%) | Use the BLS values with their period |
| 5 | BP-03 | Says the A2L refrigerant transition became mandatory on Jan 1, 2026; EPA's limit for new equipment applied from Jan 1, 2025 | Rewrite the FAQ answer from the EPA rule |
| 6 | BP-06, BP-10 | "Pricing locked in during the takeoff session" from a "live factory-direct marketplace" | Describe the cost database and zip-code averages; procurement quotes take 3–5 days for the five categories |
| 7 | BP-01, BP-04, BP-06 | Never-use speed claims: "90% reduction", "85–90%", "70–80%", "3–4x pipeline" | Replace with the RL Electric quote |
| 8 | BP-04 | Cost table credited to "RSMeans 2026 Building Construction Cost Data" with no line items, edition or city | Remove the credit, or cite the exact RSMeans lines used |
| 9 | BP-10 | "5–10% chance of a transcription error" and "after auditing thousands of digital bid sheets" have no source | Delete, or publish the audit |
| 10 | BP-06 | Market-size figures outdated: $2.62B and 10.2% CAGR are gone from Grand View Research (now $1.5B in 2025, 12.3% CAGR to 2033), and the 500K worker shortage is now 349K | Update the figures with dates |

Also worth fixing:
- **BP-04's markup maths is wrong:** a 10% margin needs an 11.1% markup, not 12.5%.
- **BP-02 states two absolutes that are false:** that there is no exchange price for lumber or rebar (CME lumber and LME rebar futures exist).
- **BP-02's schema names Hanyang Liu as author**, while the post author is "quotr-ai".
- **BP-09 calls RE:Forge "our first event"**, though Quotr exhibited at IBS and Dallas Build Expo before it.

## Patterns, and what to change in how posts are written

1. **Numbers without a source and a period.** Most wrong figures are year-on-year price changes written as round numbers. Rule: every price change cites BLS/AGC with its month range, or it goes.
2. **Quotr overreach.** Posts describe a product (live factory pricing in every takeoff, auto-scale, spec-contradiction scanning, automatic labour costing) that the live product pages don't show. Rule: Quotr capabilities come only from the [[Claim registry]] or the live /software/ page.
3. **Invented examples that look real.** "Representative" examples must use made-up company names and say so, never a real customer.
4. **Unsourced "industry" statistics.** These include "70% of pricing time", "5–10% error", "8–12% margin advantage" and "most successful firms". Rule: no source, no statistic (the [[Principles and gates]] evidence rules).
5. **Boilerplate is a claim too.** The "About Quotr.ai" footer sits on every post, so one undecided fact (HQ city) becomes a site-wide problem.
6. **Event recaps are fine as content but unverifiable.** 92 units need Quotr to confirm what happened at a booth or on stage. That is low risk, but names of speakers and session titles should be checked against the organiser's page before publishing.

## Next

- Fix the high-severity items first. Each audit note lists the exact sentence and a ready-to-paste fix. The blog lives in its own repository and a push to its `main` deploys to production, so fixes go through a pull request there.
- Audit BP-11 to BP-96 with the same method, cost and comparison posts first.
- After fixing, re-run `claim_sweep.py` so the [[Blog claim sweep]] reflects the corrected posts.

## Related

- [[Claim registry]] · [[Blog claim sweep]] · [[Blog health audit]] · [[Principles and gates]]
