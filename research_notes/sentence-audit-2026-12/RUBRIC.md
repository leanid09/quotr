# Sentence audit rubric (Quotr blog, 2026-12-01)

You audit EVERY unit in `<BP>.units.json`. One result per unit id, no skips, no merges. Write `<BP>.audit.json`:

```json
{"post": "BP-02", "results": [
  {"id": "BP-02-S001", "class": "structural", "verdict": "n/a", "claim_ids": [], "severity": "", "evidence": "", "fix": ""},
  ...
]}
```

## class (pick one)
- `quotr-fact`: a factual statement about Quotr.ai (company, people, product, features, prices, customers, performance, speed, accuracy, savings, data it holds, what "we" did/saw).
- `competitor-fact`: a factual statement about another named company or product (owner, price, features, platform, reviews).
- `external-fact`: a checkable statement about the world: statistics, prices, market trends, laws/tariffs/codes, dates, studies, events, named organisations.
- `attributed-quote`: words or views attributed to a named person or source ("Professor Minh said…", "according to AGC…").
- `definition`: defines a term or concept (check it is correct and not misleading).
- `opinion-advice`: a position, argument, recommendation, how-to step, rhetorical framing. Not checkable as true/false, but can be misleading.
- `structural`: heading, CTA, link list, alt text, title fragment with no claim, filler.

Several claims in one unit: judge the WORST one, list them all in evidence.

## verdict (pick one)
- `supported`: you verified it against a primary or reputable source. Evidence must include URL + a short exact quote from that source.
- `registry-ok`: matches a Quotr claim in the registry whose status is `in-review` or `confirmed` (give the CLM id). Check the claim note's wording; a different number is NOT registry-ok.
- `wrong`: a source contradicts it (give the source and the correct value).
- `outdated`: was true, no longer true (give the current value and date).
- `blocked`: states as settled a fact the registry marks `to-confirm` (HQ, founding year, funding amount, factory count, savings %, turnaround, accuracy %, $1.2B/300+, lead time, browser/Mac, exports, trades count…).
- `never-use`: uses wording the registry marks `never-use` (e.g. "up to 80%", "90% faster", "Nx faster", "easily integrates", "not software…", "1% acceptance", Solo/Team pricing, Quotr Pro ratings, any review count/rating/award for Quotr).
- `unsupported`: a factual claim with no source in the post that you could not verify (searched, nothing credible), OR an invented-looking statistic/precise number with no source ("5–10% chance of transcription error", "after auditing thousands of bid sheets").
- `needs-quotr`: a claim only Quotr can confirm (internal data, event details, customer statements, what happened at a booth) that is not in the registry. Not wrong, but must be confirmed before reuse.
- `misleading`: technically defensible but likely to mislead (e.g. floor price presented as typical, a competitor framed unfairly, a correlation presented as cause, a self-serving comparison with no criteria).
- `n/a`: structural or pure opinion/advice that is reasonable. (If advice is unsound or dangerous, use `misleading`.)

## severity (only when verdict is not supported / registry-ok / n/a)
- `high`: wrong fact about Quotr or a competitor, wrong price, never-use wording, fabricated-looking statistic, legal/tariff error, wrong attribution of a quote.
- `medium`: blocked TO CONFIRM fact, unsupported external statistic, outdated figure, misleading framing.
- `low`: needs-quotr detail, minor imprecision, missing date or unit.

## evidence
- For verified items: `URL — "exact short quote"`.
- For registry items: `CLM-0xx (status): …`.
- For problems: what is wrong and what the source says. Keep under ~60 words.

## fix
- For every problem: a ready-to-paste replacement sentence in plain, confident English (or "delete" / "add source: <URL>"). Keep the author's meaning where it is true. Never invent a replacement number; if no number is verifiable, write it without one or with [NEEDS DATA].
- Empty for supported / registry-ok / n/a.

## Sources you have
- Registry: `/home/user/quotr/geo-brain/00-quotr/claims/*.md` (frontmatter: claim, status, verbatim). Overview: `/home/user/quotr/geo-brain/00-quotr/Claim registry.md`. Facts: `/home/user/quotr/geo-brain/00-quotr/Entity fact sheet.md`. Competitor profiles: `/home/user/quotr/geo-brain/03-market/competitors/`.
- Saved live pages (2026-12-01): `/home/user/quotr/research_notes/source-snapshots/2026-12-01/`.
- The post source: path in the units file (`file`), under `/tmp/claude-0/-home-user/765442b9-1db0-54d6-b012-5fc7cd07545b/scratchpad/blog2/blog/src/content/blog/`.
- `registry` field on each unit = automatic pattern pre-tags (`CLM-xxx:verdict`). They are hints: confirm or override them.
- Web search and web fetch for external and competitor facts. Prefer primary sources (government, standards bodies, the company's own page, original study). Today is 2026-12-01.

## Rules
- Every unit gets a result. Run `python3 -I /tmp/claude-0/-home-user/765442b9-1db0-54d6-b012-5fc7cd07545b/scratchpad/tools/check_audit.py <BP>` until it prints OK.
- Verify every external, competitor and attributed-quote unit that contains a number, date, price, name or legal statement. For vague general statements ("material prices are volatile"), `n/a`/opinion is fine if reasonable.
- Repeated text (the same sentence in schema FAQ and in the body) gets the same verdict; say "same as S0xx" in evidence.
- Never invent a source or a quote. If you cannot verify, say `unsupported` and what you searched.
- Write only inside the audit folder. Do not edit any other file.

## Reuse from round 1 (BP-01 to BP-10, already verified — use these instead of re-researching)
- AGC producer price tables (BLS data, Oct 2025 → Oct 2026 change): `/home/user/quotr/research_notes/sentence-audit-2026-12/AGC PPI tables 2026-10.pdf` (run `pdftotext -layout` on it). Key rows "since 10/2025": gypsum −1.1, lumber & plywood +8.6, ready-mix +2.4, steel mill products +32.9, bar joists & rebar +34.1, copper & brass mill shapes +23.9, asphalt roofing +2.3, aluminum mill shapes see table. URL: https://www.agc.org/sites/default/files/users/user21902/PPI%20Tables%202026_10.pdf
- ABC workforce: 349,000 net new workers needed in 2026 (https://www.abc.org/News-Media/News-Releases/abc-construction-industry-must-attract-349000-workers-in-2026-despite-macroeconomic-headwinds). ~500,000 was the 2024 figure.
- AGC/NCCER 2026 workforce survey (2026-09-03): 88% of firms with craft openings say they are as hard or harder to fill; 42% report project delays. "92%" is the 2025 survey.
- Grand View Research construction estimating software market: USD 1.5B (2025) → USD 3.8B by 2033, 12.3% CAGR (old $2.62B / 10.2% figures are gone).
- PlanSwift and On-Screen Takeoff are ConstructConnect products, NOT Trimble (CLM-032). Any "PlanSwift (Trimble)" or "confirm with Trimble" is `wrong`, high.
- "Lava Ventures" is a typo for Llama Ventures (`wrong`, high). Seed amount is to-confirm (CLM-046): $3.5M vs $4M vs $5M → `blocked`.
- "based in San Francisco" / "headquartered in Berkeley" → `blocked` (CLM-044). 95–99% accuracy without the "internal benchmarking" label → `blocked` (CLM-051); with the label → `misleading` low if no method page is linked.
- Quotr Software prices from the user's cost database or Quotr average costs by US zip code (saved /software/ and homepage). Procurement covers windows, doors, cabinetry, flooring, bath; quote in 3–5 days. Claims that takeoff pulls "live factory-direct prices" for all materials → `misleading`, high.
- Speed multiples/percentages for Quotr ("90% faster", "up to 80%", "10x", "70–80%") → `never-use`, high. Use RL Electric's quote (20 hours → 1–2 hours, CLM-018) as the fix.
- A "representative example" that names a real customer with invented metrics → `misleading`, high.
- Markup vs margin: margin m needs markup m/(1−m).

## Reuse from round 2 (BP-11 to BP-20)
- PlanSwift (planswift.com, saved at /home/user/quotr/research_notes/source-snapshots/2026-12-01/planswift-pricing.txt and planswift-about.txt): Essential $2,000/yr for 1 seat ($1,500/seat for 2+), Core $3,000/yr ($2,500/seat for 2+); "Founded in 2007"; joined ConstructConnect in 2018; "Takeoff and estimating in one"; Takeoff BOOST AI available May 2026 to Core/Advanced Maintenance subscribers; PlanSwift 12 is 64-bit. "$1,749", "pricing not published", "launched 2005", "takeoff only" → `wrong`, high.
- Togal.AI: Growth "$299 / mo per user, billed yearly", Business custom (4+ users); demo-led, no free trial; launched 2022; integrations Ediphi, ServiceTitan, Zebel; peer-reviewed University of Kansas study (~70% time savings, within 5% of On-Screen Takeoff).
- Bluebeam Max launched May 19, 2026 with Magic Markups (automated markups) → calling Bluebeam purely manual is `outdated`.
- Quotr plans (pricing page): Lite = unlimited takeoffs, basic AI agent, on-screen takeoff tools, AI symbol detection, custom database. Plus = everything in Lite + advanced AI, AI area/symbol/wall detection, full Quotr database, 2h onboarding, project sharing, 10% off materials via Procurement. Procurement has no subscription. Bidding is not listed as Plus-only. Demo is 30 minutes.
- Quotr Service turnaround (pricing page): development cost estimates in 3–4 business days, pro formas 2–3 business days; homepage says "as fast as 24 hours, depending on scope" — still to-confirm (CLM-049) → state as settled = `blocked`; "72 hours" = `blocked`.
- Leftover AI/editor drafting notes ("One important correction", "should be positioned as", headline options, "Confirm current before publishing", SEO keyword lists shown to readers) → `misleading`, high. Links with `?utm_source=chatgpt.com` → `misleading`, low (fix: strip the parameter).
- ABC: 439,000 (2025) and 499,000 (2026) were from the Jan 2025 release; 349,000 (2026) and 456,000 (2027) from the Jan 15, 2026 release. AGC–NCCER 2026 survey: 72% report difficulty filling estimating positions; 67% expect AI to matter most in estimating/bidding.
- ABC "12.6%" = annualized all-inputs rate Jan–Feb 2026 (YoY 3.1%); AGC inputs to construction +12.4% Oct 2025→Oct 2026.

## Reuse from round 3 (BP-21 to BP-30)
- Beam AI (ibeam.ai/pricing, saved at /home/user/quotr/research_notes/source-snapshots/2026-12-01/beam-ai-pricing.txt): Do It Yourself "Starts at $8K annual license per trade"; Done For You "Starts at $25K annual license"; Aerial from $10K. Site is ibeam.ai (not beamai.com). "Beam is quote-based / prices not published" → `wrong`, high. Includes estimates and bid management; sells to subs, GCs, suppliers.
- STACK: Premium $299/user/mo with AI takeoffs, Pro $349; free tier has core takeoff tools only, no AI. ~4.5/5 across 1,300+ reviews (Capterra) per Quotr's own page — date any review count.
- Aprao: cloud, AI-connected, imports offering memos/briefs/spreadsheets, no drawing takeoff, $4,000/yr, 7-day trial.
- Tariffs: IEEPA ruling Learning Resources v. Trump decided Feb 20, 2026 (Nov 2025 was oral argument); Section 232 unaffected (not "explicitly preserved"). Copper 50% Section 232 took effect Aug 1, 2025 (Proclamation 10962), on copper content only until Apr 6, 2026. The IEEPA 10% baseline was struck down; a Section 122 10% surcharge ran Feb 24–Jul 24, 2026 (CBP CSMS 67844987). June 1, 2026 proclamation (effective June 8) added Annex I-C and expanded Annex III; core 50% steel/aluminum/copper and 25% rates unchanged as of AGC's Nov 2026 update. Steel conduit is a steel article at 50%. The 15% tier is a combined-duty cap for Annex III products until Dec 31, 2027.
- AGC/Sage 2026 survey (cited in Deloitte's 2027 outlook): 61% of firms use or plan to increase AI investment (up from 44%); 23% use AI for estimating; 20% for design/preconstruction. ENR 2026 Top 400: Turner #1 ($28.3B), Bechtel #2, Kiewit #4, DPR #7, Skanska #17.
- Tariff cost per home: $30B / ~$17,500 per home is Center for American Progress (built on Urban-Brookings TPC), not Brookings or NAHB. Cushman & Wakefield: +6% materials, +3% total project cost.
- Recurring Quotr defects to flag: a "15-minute audit/walkthrough" CTA (real demo is 30 min) → `wrong`, high; links wrapped in google.com/search URLs → `misleading`, medium; `application/ld-json` (should be `ld+json`) → `misleading`, medium; first-person case written by a Quotr employee with no disclosure → `misleading`, medium; claims that Quotr Software builds live pro formas, predicts costs, or offsets tariffs via procurement for metals/electrical → `misleading` or `wrong`, high.
- NEC: conduit fill 53/31/40%; 360° of bends between pull points (e.g. 358.26 for EMT); nominal voltages 120/240 (not 110/220). In US National CAD Standard, S = Structural.
