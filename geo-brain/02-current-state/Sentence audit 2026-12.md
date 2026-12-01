---
type: log
description: 'Sentence-by-sentence fact audit of the first 40 Quotr blog posts (BP-01 to BP-40): 8,646 units, 1,941 factual claims, 695 verified, 1,275 problems.'
aliases:
- Sentence audit
last_verified: 2026-12-01
verify_every_days: 90
cssclasses:
- wide
---
# Sentence audit, December 2026 (BP-01 to BP-40)

> [!abstract] What this page is for
> The results of checking **every sentence** of Quotr's first 40 blog posts as a claim: body text, headings, list items, table rows, titles, alt text and the FAQ/schema text that AI engines read. Each post has its own note with every unit, its verdict, the evidence and a ready-to-paste fix.

> [!info]- Sources and method
> Posts: the blog source in the `Quotr-GEO-AEO` repository (`blog/src/content/blog/`, snapshot of Quotr-io/Quotr_Blog at c67ba75, 2026-11-30). Each post was split by script into numbered units (every sentence, heading, list item, table row, frontmatter text and schema string). Each unit was classed and judged against the [[Claim registry]], the saved live pages in `research_notes/source-snapshots/2026-12-01/` and primary web sources (BLS/AGC producer price tables, ABC, IRS, EPA, Grand View Research, event organisers). A coverage check confirmed one verdict per unit for all 40 posts. In round 4 the extractor was fixed to read schema wrapped in a `<script>` tag; 145 schema strings in six posts (BP-09, BP-24, BP-29, BP-30, BP-35, BP-36) that had been recorded as one unparsed block were then audited, and those posts' figures below include them. Findings re-checked by hand against the primary source before publishing: round 1, ABC 349,000, the AGC gypsum, lumber, ready-mix, copper and rebar rows, and the markup maths; round 2, the drafting notes in the BP-16 source, Quotr's plan features (BP-15), and PlanSwift's published prices and founding year (BP-20); round 3, Beam AI's published prices (BP-24), the broken schema tag and "10x faster" in BP-30, and the IEEPA date and "Llama Capital" in BP-23; round 4, STACK's pricing page (BP-32, BP-34), the BP-40 labour-cost arithmetic, and the round-3 vendor facts reused. Raw data: `research_notes/sentence-audit-2026-12/`.

---

## Both rounds at a glance

| Round | Posts | Units | Factual claims | Verified | Problems | High |
|---|---|---|---|---|---|---|
| 1 | BP-01 to BP-10 | 1,309 | 408 | 63 (15%) | 336 | 43 |
| 2 | BP-11 to BP-20 | 2,456 | 486 | 212 (44%) | 293 | 40 |
| 3 | BP-21 to BP-30 | 2,036 | 464 | 134 (29%) | 327 | 45 |
| 4 | BP-31 to BP-40 | 2,845 | 583 | 286 (49%) | 319 | 71 |
| **Total** | **40** | **8,646** | **1,941** | **695 (36%)** | **1,275** | **199** |

Round 2 posts verify far better because they lean on Quotr's own documented product (prices, features, the RL Electric quote) instead of market statistics. Their problems cluster in three posts: [[BP-20 sentence audit|BP-20]] (PlanSwift facts), [[BP-12 sentence audit|BP-12]] (accuracy figures) and [[BP-16 sentence audit|BP-16]] (drafting notes left in the post).

## Round 4: BP-31 to BP-40

| Post | Units | Factual claims | Verified | Problems | High | Medium | Low | Audit |
|---|---|---|---|---|---|---|---|---|
| [[BP-31 tariff aware estimating material escalation every bid\|BP-31]] Tariff-aware estimating | 460 | 92 | 45 | 52 | 27 | 6 | 19 | [[BP-31 sentence audit]] |
| [[BP-32 best togal ai alternatives\|BP-32]] Best Togal.AI alternatives | 114 | 52 | 27 | 32 | 4 | 14 | 14 | [[BP-32 sentence audit]] |
| [[BP-33 hvac estimating software 2026 buyers guide\|BP-33]] HVAC software buyer's guide | 132 | 20 | 4 | 14 | 3 | 5 | 6 | [[BP-33 sentence audit]] |
| [[BP-34 quotr ai vs stack browser first takeoff procurement\|BP-34]] Quotr vs STACK | 165 | 80 | 32 | 50 | 11 | 14 | 25 | [[BP-34 sentence audit]] |
| [[BP-35 construction cost index q1 2026 ppi rsmeans mortenson\|BP-35]] Cost index Q1 2026 | 401 | 71 | 49 | 22 | 0 | 1 | 21 | [[BP-35 sentence audit]] |
| [[BP-36 how to estimate drywall framing commercial floor plan\|BP-36]] Drywall and framing estimating | 581 | 37 | 22 | 13 | 0 | 3 | 10 | [[BP-36 sentence audit]] |
| [[BP-37 electrical estimating software buyers guide\|BP-37]] Electrical software buyer's guide | 197 | 45 | 14 | 31 | 4 | 15 | 12 | [[BP-37 sentence audit]] |
| [[BP-38 takeoff to buyout construction estimating procurement platform\|BP-38]] Takeoff to buyout | 426 | 61 | 41 | 18 | 1 | 3 | 14 | [[BP-38 sentence audit]] |
| [[BP-39 quotr ai vs beam ai takeoff estimating comparison\|BP-39]] Quotr vs Beam AI | 168 | 80 | 35 | 56 | 17 | 17 | 22 | [[BP-39 sentence audit]] |
| [[BP-40 commercial signage takeoff sign schedule bid package\|BP-40]] Commercial signage takeoff | 201 | 45 | 17 | 31 | 4 | 6 | 21 | [[BP-40 sentence audit]] |
| **Total** | **2,845** | **583** | **286** | **319** | **71** | **84** | **164** | |

In BP-31 one sentence often spans several source lines, so a single false claim can count as 3–5 units; its high count overstates the number of distinct false claims.

### Round 4: the 10 most serious problems

| # | Post | Problem | Fix |
|---|---|---|---|
| 1 | BP-31 | **The headline feature doesn't exist.** "Quotr.ai bakes material escalation into every bid", an "AI bid-comparison parser" showing tariff inclusion and lead times, tariff-exposure flagging, buyout-timing links. No live Quotr page or registry claim shows any of it | Rewrite around the real features: takeoff, cost database or zip averages, side-by-side quote comparison, proposals |
| 2 | BP-39 | **Beam AI misdescribed**: "pricing is quote-based" (Beam publishes $8K and $25K starting prices) and "Beam returns quantities you still have to price" (Beam delivers estimates and has bid management) ([[CLM-037 Beam AI done-for-you price\|CLM-037]]) | Use ibeam.ai/pricing; state Beam's strengths |
| 3 | BP-34 | **STACK pricing wrong**: "$2,599–$2,999/yr, AI on the higher tier, team discounts". STACK's page: Premium $299/user/mo with AI Takeoffs, Pro $349, a free plan, 12-month terms. "In business since 2000" has no source | Quote stackct.com with the date |
| 4 | BP-32 | **Four competitor prices wrong in one table**: Togal "not public" ($299/mo), PlanSwift ~$1,749 ($2,000/$3,000), STACK ~$2,988–3,588 (wrong tiers), Kreo ~$35/mo ($100; AI from $175) | Replace with each vendor's published price |
| 5 | BP-34, BP-39 | **Drafting notes shown to readers**: "Re-check quarterly", "confirm on STACK's site", "Confirm with Beam what its product includes", "Confirm current before publishing" | Delete |
| 6 | BP-33, BP-37 | **"Factory-direct pricing" for HVAC equipment and for wire and conduit**; procurement covers 5 non-MEP categories | Describe the cost database / zip averages |
| 7 | BP-33, BP-37, BP-39, BP-40 | **Never-use speed claims**: "4–8 hours to a 20–30 minute review", "a full day to 20–30 minutes", "up to 80%", "10x faster" | RL Electric quote |
| 8 | BP-40 | **Arithmetic error**: 8 minutes × 100 signs = 13.3 hours, about $1,000–2,000 at a burdened rate, not "a low-five-figure swing" | Correct the figure |
| 9 | BP-36 | **A two-layer-per-side wall is called "one-hour rated"** (three places). That is the typical two-hour build; readers would double board and finishing on 1-hour walls | Call it two-hour rated |
| 10 | BP-37 | **Event box still invites readers to NECA 2026** (Oct 4–7), which is over; the booth number is on no Quotr record | Remove or turn into a recap |

Also found in round 4:
- **BP-34 compares against the wrong plan.** Its "lower monthly price" puts Quotr Plus ($299.90) against STACK Premium ($299).
- **BP-34's schema AggregateRating** uses STACK's G2 reviews.
- **Author mismatch in BP-39:** the schema names Hanyang Liu while the byline is Xian Li.
- **Unconfirmed in BP-24's schema:** it says `"operatingSystem": "Web"`, which is still to-confirm ([[CLM-056 Runs in a browser|CLM-056]]).
- **Clean posts:** BP-35 (cost index) and BP-36 (drywall) are the best-sourced posts so far. BP-35's index values matched the government price data (FRED) on the day before publication; the government has since revised four months slightly.

## Round 3: BP-21 to BP-30

| Post | Units | Factual claims | Verified | Problems | High | Medium | Low | Audit |
|---|---|---|---|---|---|---|---|---|
| [[BP-21 how to estimate electrical work from drawings conduit devices labor\|BP-21]] Estimating electrical work | 184 | 32 | 12 | 12 | 0 | 4 | 8 | [[BP-21 sentence audit]] |
| [[BP-22 real estate pro forma software comparison\|BP-22]] Pro forma software vs Aprao | 90 | 29 | 6 | 30 | 9 | 15 | 6 | [[BP-22 sentence audit]] |
| [[BP-23 tariff impact construction costs 2026 steel aluminum copper\|BP-23]] Tariff impact 2026 | 219 | 98 | 16 | 80 | 15 | 54 | 11 | [[BP-23 sentence audit]] |
| [[BP-24 best ai construction estimating software 2026\|BP-24]] Best AI estimating software | 166 | 62 | 26 | 44 | 14 | 11 | 19 | [[BP-24 sentence audit]] |
| [[BP-25 quotr developer desk underwriting grade estimates 72 hours\|BP-25]] Developer Desk, 72 hours | 363 | 90 | 37 | 46 | 0 | 10 | 36 | [[BP-25 sentence audit]] |
| [[BP-26 quotr vs excel\|BP-26]] Quotr vs Excel | 193 | 30 | 8 | 22 | 2 | 10 | 10 | [[BP-26 sentence audit]] |
| [[BP-27 state of ai in preconstruction 2026 adoption roi enr top 400 gcs\|BP-27]] State of AI in preconstruction | 319 | 25 | 17 | 26 | 1 | 11 | 14 | [[BP-27 sentence audit]] |
| [[BP-28 how to bid commercial construction projects subcontractor estimating takeoff guide\|BP-28]] Bidding commercial work | 230 | 13 | 4 | 5 | 0 | 1 | 4 | [[BP-28 sentence audit]] |
| [[BP-29 the proforma that never stops changing\|BP-29]] The pro forma that never stops changing | 79 | 33 | 1 | 16 | 3 | 5 | 8 | [[BP-29 sentence audit]] |
| [[BP-30 commercial electrical takeoff drawings to proposal\|BP-30]] Commercial electrical takeoff | 193 | 52 | 7 | 46 | 1 | 19 | 26 | [[BP-30 sentence audit]] |
| **Total** | **2,036** | **464** | **134** | **327** | **45** | **140** | **142** | |

### Round 3: the 10 most serious problems

| # | Post | Problem | Fix |
|---|---|---|---|
| 1 | BP-23 | **Tariff law errors.** Dates the IEEPA ruling "November 2025" (decided Feb 20, 2026; November was oral argument) and says it "explicitly preserved Section 232". Dates the copper 50% tariff to Aug 18 (it took effect Aug 1, 2025, Proclamation 10962). Lists a "10% global baseline" that was struck down; a separate Section 122 surcharge ran Feb 24 to Jul 24, 2026 | Rewrite the tariff table from the proclamations and CBP notices, dated |
| 2 | BP-23 | **Quotr "procurement engine" offsets 8–15% of copper tariff cost.** Procurement doesn't cover electrical or metals, the percentages have no source, and factory-direct imports still pay Section 232 duties | Delete the claim |
| 3 | BP-23 | **Customer and investor errors**: "Llama Capital" (it is Llama Ventures, Quotr's seed investor), an altered Biltwise quote, PlanSwift at "$1,749/seat" | Correct names, quote and price ([[CLM-036 PlanSwift price\|CLM-036]]) |
| 4 | BP-24 | **Competitor facts wrong.** PlanSwift "manual, no AI, one-time desktop license". Beam AI "quote-based", though it publishes prices from $8K and $25K a year ([[CLM-037 Beam AI done-for-you price\|CLM-037]]). Beam's site given as beamai.com instead of ibeam.ai | Use each vendor's own pricing page |
| 5 | BP-24 | **Drafting notes visible** ("confirm before publishing", "unlike the September update", a placeholder caption, a "[confirm]" link). Quotr ranks itself #1 with no published scores | Delete the notes; publish criteria or drop the ranking |
| 6 | BP-22, BP-29 | **Invented product capabilities**: Quotr Software builds a live pro forma (capital stack, interest, IRR updating automatically), and "Quotr.ai's model delivers reliable predictions in the three-to-four-month window". No Quotr page describes either | Describe the Service pro forma (2–3 business days) |
| 7 | BP-22, BP-29 | **CTA offers a "15-Minute Preconstruction Audit"**; the site offers a 30-minute demo. BP-22 also wraps 5 links in Google search URLs | Use the real demo link; unwrap the links |
| 8 | BP-30 | **"Close to 10x faster"** (never-use), in a first-person case written by Quotr's CTO without disclosure. "S sheets" called security drawings (S means Structural) | Use the RL Electric quote; disclose the author's role |
| 9 | BP-25 | **"Underwriting-grade estimates in 72 hours"** in the title, URL and 5 body sentences. No Quotr page says 72 hours ([[CLM-049 Service turnaround\|CLM-049]]) | Use the pricing-page turnaround once Quotr confirms it |
| 10 | BP-27 | **Promises "adoption and ROI" data it never gives**, and credits AI lessons to Turner, Bechtel and Kiewit with no source; SEO commentary shown to readers | Use the AGC/Sage 2026 survey figures; cut the unsourced firm "lessons" |

Also found in round 3:
- **Broken structured data:** BP-29 and BP-30 use `application/ld-json` instead of `application/ld+json`, so search engines ignore their schema.
- **ChatGPT tracking links:** BP-27 is the second post with `utm_source=chatgpt.com` links.
- **Unsourced numbers:** BP-26 gives an unsourced Excel "92–96% accuracy". BP-21 gives unsourced labor shares ("40–60% of job cost") and margins.
- **Clean posts:** BP-28 (bidding guide) and BP-21 (electrical method) are technically sound.

## Round 2: BP-11 to BP-20

| Post | Units | Factual claims | Verified | Problems | High | Medium | Low | Audit |
|---|---|---|---|---|---|---|---|---|
| [[BP-11 how ai construction estimating works\|BP-11]] How AI estimating works | 84 | 37 | 4 | 31 | 6 | 8 | 17 | [[BP-11 sentence audit]] |
| [[BP-12 is ai takeoff actually accurate yet\|BP-12]] Is AI takeoff accurate yet | 149 | 30 | 0 | 35 | 3 | 20 | 12 | [[BP-12 sentence audit]] |
| [[BP-13 blueprint to priced estimate workflow\|BP-13]] Blueprint to priced estimate | 343 | 58 | 39 | 17 | 1 | 7 | 9 | [[BP-13 sentence audit]] |
| [[BP-14 nhca build the builder 2026 recap\|BP-14]] NHCA Build the Builder | 33 | 10 | 0 | 10 | 0 | 1 | 9 | [[BP-14 sentence audit]] |
| [[BP-15 quotr vs togal ai comparison 2026\|BP-15]] Quotr vs Togal | 241 | 100 | 64 | 37 | 4 | 12 | 21 | [[BP-15 sentence audit]] |
| [[BP-16 construction labor shortage ai adoption 2026\|BP-16]] Labor gap 2026 | 352 | 40 | 30 | 29 | 4 | 9 | 16 | [[BP-16 sentence audit]] |
| [[BP-17 how to do construction takeoff pdf blueprint\|BP-17]] Takeoff from a PDF | 441 | 27 | 17 | 8 | 0 | 0 | 8 | [[BP-17 sentence audit]] |
| [[BP-18 ai that reads construction drawings chat with blueprints\|BP-18]] Chat with blueprints | 347 | 32 | 24 | 2 | 0 | 0 | 2 | [[BP-18 sentence audit]] |
| [[BP-19 ai construction estimating software buyers guide\|BP-19]] Buyer's guide | 228 | 31 | 4 | 32 | 2 | 18 | 12 | [[BP-19 sentence audit]] |
| [[BP-20 quotr ai vs planswift ai takeoff procurement comparison 2026\|BP-20]] Quotr vs PlanSwift | 238 | 121 | 30 | 92 | 20 | 39 | 33 | [[BP-20 sentence audit]] |
| **Total** | **2,456** | **486** | **212** | **293** | **40** | **114** | **139** | |

### Round 2: the 10 most serious problems

| # | Post | Problem | Fix |
|---|---|---|---|
| 1 | BP-16 | **ChatGPT drafting notes are published as body copy**: "One important correction:", "That keeps the strong number while avoiding a factual mismatch", a block of headline options, and four "Quotr.ai should be positioned as…" lines. Five links carry `?utm_source=chatgpt.com` | Delete the notes; strip the tracking parameter (2 posts on the blog have it) |
| 2 | BP-20 | **PlanSwift price wrong.** Says pricing "isn't published" and is "about $1,749–$2,000". [planswift.com/pricing](https://www.planswift.com/pricing/) lists Essential $2,000/yr and Core $3,000/yr ([[CLM-036 PlanSwift price\|CLM-036]]) | Quote the published prices with the date |
| 3 | BP-20 | **PlanSwift history wrong.** Says it launched in 2005 (its site says "Founded in 2007"), that Takeoff Boost arrived in 2024 (PlanSwift says May 2026), and that it is "takeoff only" (it sells "Takeoff and estimating in one") | Correct each fact from planswift.com |
| 4 | BP-11, BP-12, BP-13, BP-19, BP-20 | **Pricing overstated again**: a "live factory-direct marketplace", "price locked in-session" for steel, copper and lumber, "buyable price" from the factory network | Software prices from your cost database or zip-code averages; procurement is a 3–5 day quote for 5 categories |
| 5 | BP-15 | **Wrong plan facts**: "Plus adds bidding and procurement". Procurement needs no subscription (Plus gets 10% off) and bidding is not listed as Plus-only | Use the pricing-page plan lists |
| 6 | BP-11, BP-12, BP-15, BP-19 | **Never-use speed claims**: "6 hours to 20 minutes", "bid 3x more work", "up to 80%" | Replace with the RL Electric quote |
| 7 | BP-12 | **Accuracy figures with no source**: human accuracy "92–96% (industry studies)", per-category 95–99%, "the highest measured accuracy" | Remove, or publish the method |
| 8 | BP-13 | **"Priced estimate in 12 minutes"** headline, repeated 5 times, has no source | Drop the number until Quotr has a measured benchmark |
| 9 | BP-15 | **Unfair Togal comparison**: Togal is framed as architectural-only and its peer-reviewed University of Kansas study is left out | Add Togal's trade coverage and the study |
| 10 | BP-19 | **Slug bug**: the slug "AI-Construction-Estimating Software-Buyers-Guide" (mixed case, with a space) publishes a URL that returns 404 | `slug: ai-construction-estimating-software-buyers-guide` |

Also worth fixing in round 2:
- **BP-15** says "Founded 2024" and "$4M seed", both still undecided ([[CLM-045 Founding year|CLM-045]], [[CLM-046 Funding amount|CLM-046]]), and shows an internal note, "Confirm current before publishing".
- **BP-17** shows a list of SEO search phrases ("relevant for buyers searching for:") to readers.
- **BP-12** calls Bluebeam purely manual, but Bluebeam Max (May 2026) automates markups.
- **BP-11** offers a "15-minute walkthrough" (the site offers a 30-minute demo) and has the typo "Book you specialized demo".

---

# Round 1: BP-01 to BP-10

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
| [[BP-09 re forge sf 2026 recap\|BP-09]] RE:Forge SF recap | 109 | 26 | 1 | 24 | 0 | 1 | 23 | [[BP-09 sentence audit]] |
| [[BP-10 construction estimating mistakes to avoid\|BP-10]] 12 estimating mistakes | 98 | 17 | 1 | 16 | 2 | 8 | 6 | [[BP-10 sentence audit]] |
| **Total** | **1,309** | **408** | **63** | **336** | **43** | **163** | **130** | |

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

- **Round 4 adds one:** a Quotr feature named in a headline must exist on a live product page before the post ships (BP-31's escalation feature did not).
- **Round 3 adds two:** never describe a Quotr capability that is not on a live Quotr page (live pro formas, cost-prediction models, procurement for metals); and check tariff and legal facts against the proclamation or court record on publish day.
- **Round 2 adds three must-fix patterns:** remove AI drafting notes and `utm_source=chatgpt.com` links before publishing; fact-check every competitor fact on the competitor's own site on publish day; never put a speed figure in a headline without a measured method.

- Fix the high-severity items first. Each audit note lists the exact sentence and a ready-to-paste fix. The blog lives in its own repository and a push to its `main` deploys to production, so fixes go through a pull request there.
- Audit BP-41 to BP-96 with the same method, cost and comparison posts first.
- After fixing, re-run `claim_sweep.py` so the [[Blog claim sweep]] reflects the corrected posts.

## Related

- [[Claim registry]] · [[Blog claim sweep]] · [[Blog health audit]] · [[Principles and gates]]
