# Quotr's internal evidence on geography (for the "use case × trade × place" content decision)

Scope: only the two local repos, `/home/user/quotr` (Obsidian vault) and `/home/user/Quotr-GEO-AEO`. Read 2026-12-02. Nothing was changed except this file. Source links are local file paths. Labels: **Confirmed** = stated in a dated snapshot or a measured internal record. **TO CONFIRM** = the vault marks it open, or sources conflict. **Assumption** = a plan, hypothesis or judgment by the research team, not Quotr data. `content/confidential/` was not opened. Customer and prospect identities are left out on purpose.

## 1. Which prompts in the prompt library name a place?

### Takeaway
14 of 282 prompts (about 5%) name a place. Add the two Canada/China tariff questions and the list reaches 17–19 (6–7%). The place is almost always **California/LA**, **China** (the sourcing origin) or **"US"**. No prompt names Texas, Florida or any other state or metro. None pairs a trade with a place (for example "drywall takeoff in Texas"). Only 5 place-bearing prompts are in the 53-prompt tracking set, and none of the 5 is a California prompt except L-134 (LA fires).

### Cited Findings
- The library holds 282 prompt notes: 48 Decide (D-), 88 Compare (E-), 146 Learn (L-). 53 have `tracking: true`. — [prompts folder](/home/user/quotr/geo-brain/04-prompt-library/prompts/)
- **US states and metros (California and LA only):**
  - D-044 "does Quotr procurement deliver outside California". Decide, High, page_status existing, `to_confirm: true`, not tracked, "Not tested or seen yet". — [D-044](/home/user/quotr/geo-brain/04-prompt-library/prompts/D-044%20does%20Quotr%20procurement%20deliver%20outside%20California.md)
  - E-075 "best construction estimating services in California". Compare, High, existing (maps to /blog/construction-estimating-services-california/), not tracked, never tested. — [E-075](/home/user/quotr/geo-brain/04-prompt-library/prompts/E-075%20best%20construction%20estimating%20services%20in%20California.md)
  - L-118 "how long does it take to ship building materials from China to California". Learn, High, new-page, `to_confirm`, not tracked. — [L-118](/home/user/quotr/geo-brain/04-prompt-library/prompts/L-118%20how%20long%20does%20it%20take%20to%20ship%20building%20materials%20from%20China%20to%20California.md)
  - L-131 "cost per unit to build a garden-style apartment in California 2026". Learn, High, new-page, not tracked. — [prompts folder](/home/user/quotr/geo-brain/04-prompt-library/prompts/)
  - L-132 "how much does it cost to build a house per square foot in California 2026". Learn, High, new-page ("NEW PAGE NEEDED: residential $/sq ft by region"), not tracked. — [L-132](/home/user/quotr/geo-brain/04-prompt-library/prompts/L-132%20how%20much%20does%20it%20cost%20to%20build%20a%20house%20per%20square%20foot%20in%20California%202026.md)
  - L-133 "how much does it cost to build an ADU in California 2026". Learn, High, new-page, not tracked. — [prompts folder](/home/user/quotr/geo-brain/04-prompt-library/prompts/)
  - L-134 "how much does it cost to rebuild a house after the LA fires per square foot 2026". Learn, High, new-page, **tracked T47, tier B**. — [L-134 / S12 run](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20S12.md)
- **Hyper-local wording:**
  - E-078 "electrical takeoff services near me". Compare, Med, existing (electrical-estimating-services post), not tracked.
  - E-065 "estimating software that uses local material prices by zip code". Compare, Med, optimize (/software/), not tracked. — [E-078](/home/user/quotr/geo-brain/04-prompt-library/prompts/E-078%20electrical%20takeoff%20services%20near%20me.md); [E-065](/home/user/quotr/geo-brain/04-prompt-library/prompts/E-065%20estimating%20software%20that%20uses%20local%20material%20prices%20by%20zip%20code.md)
- **Country (US):**
  - E-082 "where can US contractors buy cabinets, windows and flooring factory direct at wholesale prices". High, optimize, **tracked T14, tier A**. — [C14 run](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20C14.md)
- **Origin country (China / overseas), all in group 1.4/2.6 procurement:**
  - L-065 porcelain tile from China (High, new-page)
  - L-109 import from China (High, **T33 tier A**)
  - L-114 cabinet/vanity tariffs from China 2026 (High, **T48 tier A**)
  - L-119 40ft container from China (Med)
  - L-120 still worth importing from China after tariffs (High)
  - L-121 quality of Chinese factories (High)
  - E-081 "…direct from factories overseas platform" (High, **T10 tier B**)
  - E-083 "…factory-direct from overseas manufacturers…" (High, **T43 tier B**)
  - L-122 "what to know before sourcing building materials in Foshan" (target of R-09)
  - L-056 "tariffs on Canadian lumber" (High, optimize, not tracked)
  - — [prompts folder](/home/user/quotr/geo-brain/04-prompt-library/prompts/); [R-09](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-09%20How%20to%20import%20building%20materials%20from%20China%20for%20a%20US%20project.md)
- **Personas note lists more geo stems that are not prompt notes:**
  - "how much does an ADU cost to build in the Bay Area?"
  - "how to budget a spec home build in the Bay Area"
  - a "[California]" placeholder in the $/sq ft stem
  - the service-buyer objection "Will they understand my trade and region?"
  - — [Audiences and personas](/home/user/quotr/geo-brain/00-quotr/Audiences%20and%20personas.md) (lines ~246–303, 423)
- **24 regional prompts were proposed (RG-01…RG-24) but never added to the vault library or tracking set.** They cover:
  - software × state (TX, FL, CA)
  - cost × state/metro (Texas drywall, Florida house $/sq ft, Bay Area cabinets, Phoenix LVP)
  - port/landed cost (Houston, LA, "cheapest US port")
  - regional tariff impact
  - 5 Spanish prompts
  - The proposed method runs each prompt "located" and "non-located". — [regional_geo_seo.md §7](/home/user/quotr/research_notes/Quotr%20GEO%20playbook%20and%20contract%20review/regional_geo_seo.md)
- The prompt-universe method lists geography as one rung of the "qualifier ladder" (trade, geography, budget, timing, company size). It says qualified prompts are "where a smaller brand can actually win". — [Prompt universe.md](/home/user/quotr/geo-brain/09-geo-os/Prompt%20universe.md)
- Prompt-library rule 1: "Do not build one page per prompt… pages made mainly for every variation of a query can count as scaled content abuse." — [Prompt library.md](/home/user/quotr/geo-brain/04-prompt-library/Prompt%20library.md) (line 83)

### Inferences
- Today the library's geography mirrors Quotr's footprint (California + China sourcing). It does not reflect where demand for "X use case for Y trade in Z place" may exist. The pattern the user asked about (trade × state) has no prompt and no test at all.
- The geo prompts that are tracked are the procurement/China ones. The California cost and service prompts (E-075, L-131–L-133) are all High priority but untracked, so there is no baseline for them.

### Gaps
- No search volume or Trends data exists in either repo for any geo-qualified prompt.
- There are no Texas, Florida, Southeast or other-metro prompts to test against.

## 2. What did AI test runs show for location-specific prompts?

### Takeaway
Only one test so far named a US place: S12, the LA fire rebuild. Quotr was absent, and the answer cited Bloomberg plus four local LA contractors. The geo-adjacent procurement tests (US/China/overseas) cited local "factory direct" dealers, sourcing agents, logistics firms and government/media sources. Quotr was named only on S6, a prompt worded like Quotr's own copy, and that position was unstable. All runs were single Perplexity Sonar API runs on 2026-09-25. No run used a location setting, and none compared a located run with a non-located one.

### Cited Findings
- **S12 / T47 (LA fires rebuild cost):** Quotr not named. "$400–$800+/sq ft from Bloomberg and local GCs (Benson Construction, Amerbuild, UBIC, Vaisman). Quotr sells a 'Fast Cost Estimation (Residential LA Fire Rebuilding)' sample but was absent." — [S12](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20S12.md)
- **C14 / T14 ("US contractors buy … factory direct"):** Quotr not named and quotr.ai not cited. The engine named regional/local factory-direct dealers: Build Source, Platinum Direct, Floor Daddy Depot, Shop At Home Cabinets, SD Wood, Floor Kitchen Resource, Universal Factory Direct, Northeast Factory Direct. — [C14](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20C14.md)
- **C10 / T10 ("…direct from factories overseas platform"):** Quotr not named. quotr.ai/blog/ddp-construction-materials/ was retrieved only. Named: Alibaba, Global Trade Plaza, Port2Site, AGTS, Marteu, BRKZ, ZeroGap, Commervia. — [C10](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20C10.md)
- **S6 / T43 (prompt echoes Quotr's wording):** Quotr named 1st in the original run and 3rd of 6 in the re-run. It was filed under "China factory-direct, project sourcing". "Buyer-style phrasings (C10, C14) do not surface Quotr." — [S6](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20S6.md)
- **P8 / T33 (import from China):** no brand named. Cited sourcing agents and logistics firms (tonlexing x4, gerudologistics, georgeintl, dragonsourcing …). — [P8](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20P8.md)
- **N1 / T48 (China cabinet tariffs):** no vendor. Cited the White House, CNN, C.H. Robinson, Clark Hill, STR and Allyn. — [N1](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20N1.md)
- **S11 / T46 (2026 tariffs on builders):** "Only public / media sources: JEC, Brookings, NAHB, Construction Dive, Skanska, Cushman & Wakefield, HousingWire, CT Public. No software vendor at all." — [S11](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/2026-09-25%20Perplexity%20S11.md)
- **Untested:**
  - D-044, E-075, E-078, L-118, L-131, L-132 and L-133 are all "Not tested or seen yet". — [prompt notes](/home/user/quotr/geo-brain/04-prompt-library/prompts/)
  - The test-runs folder holds 64 runs, all from 2026-09. No later run exists. — [test-runs/2026-09](/home/user/quotr/geo-brain/07-measurement/test-runs/2026-09/)
- The tracking protocol sets Google AI Mode to "Signed out, private window, US location". Location is fixed at country level only. — [Tracking set.md](/home/user/quotr/geo-brain/04-prompt-library/Tracking%20set.md) (line 82)
- **Earlier research:** no engine has been shown to add a user's city to a non-local prompt. A located/non-located test "would settle geography behavior" but was not run. — [cross_us_geography_index.md §9 and Gaps](/home/user/quotr/research_notes/Quotr%20ICP%20psychology%20and%20GEO%20system/cross_us_geography_index.md); [Quotr ICP psychology and GEO system report](/home/user/quotr/reports/Quotr%20ICP%20psychology%20and%20GEO%20system.md) (line 296)
- **Same conclusion in the contract research:**
  - Engines localize local-business questions, not B2B software recommendations.
  - "A web search for state-specific construction estimating software returned only national listicles. No study shows engines changing SaaS recommendations by US state [Known gap]."
  - Country and language change brand lists sharply.
  - — [Quotr GEO playbook and contract review report](/home/user/quotr/reports/Quotr%20GEO%20playbook%20and%20contract%20review.md) (section "Regional plays should sell cost data by place, never software by state")
- The internal record of a consultant's claim that "AI answers vary by location (Florida vs California, Louisiana vs California zip codes)" is an anecdote from a Nov 6 meeting, not a logged test. — [internal_context_and_proposal.md](/home/user/quotr/research_notes/Quotr%20GEO%20playbook%20and%20contract%20review/internal_context_and_proposal.md) (line 144)

### Inferences
- **Where a place is in the prompt, the winners are local providers or place-specific content** (LA GCs, regional dealers). Generic software brands do not win there. A Quotr page would need genuinely local content to compete.
- **Evidence base for "AI takeoff for drywall subs in Texas":** none. No test, no prompt, and the only research on the point (engines do not localize SaaS lists) argues against expecting a lift.

### Gaps
- No located vs non-located test exists, and there are no multi-engine runs (ChatGPT, Google AI Mode, Gemini) for any geo prompt.
- None of the California cost or service prompts has a baseline.

## 3. What does the content plan say about geography, city pages and location variations, and why?

### Takeaway
Every planning document makes the same split.
- **Place-specific cost, rules and procurement data pages are endorsed,** California first: R-21 LA rebuild, R-55 California costs, and R-19/R-40 regional data.
- **"[Service/software] in [city/state]" variations are a "stop".** The plans cite Google's scaled-content and doorway policies and the overlap among about 12 existing service posts.

The one exception in the tooling: the gtm-flywheel config still defines a `location_service` page type ("Construction Estimating Services in {label}") with LocalBusiness schema. The Content OS workbook schedules 26 of 195 articles as "Regional GEO" (Bay Area, LA, California, Florida, Spanish).

### Cited Findings
- **Content priorities, "What to stop or slow down":** "More '[trade] estimating services' and city-by-city variations. About 12 service posts already overlap; Google warns against pages made for every query variation." It also warns that thin trade pages (~25 words) "can look like doorway pages". — [Content priorities.md](/home/user/quotr/geo-brain/05-content-strategy/Content%20priorities.md) (lines 338, 393, 402)
- **Content priorities, open question for Quotr:** "Which delivery area (California only or all US)?" — [Content priorities.md](/home/user/quotr/geo-brain/05-content-strategy/Content%20priorities.md) (line 463)
- **Content roadmap rule 5:** "One page per real question, not per wording." — [Content roadmap.md](/home/user/quotr/geo-brain/05-content-strategy/Content%20roadmap.md) (line 43)
- **Content roadmap schedule:**
  - Dec 2026: "LA rebuild guide; … LA estimate anonymized"
  - Mar 2027: "developer and California cost guides"
  - — [Content roadmap.md](/home/user/quotr/geo-brain/05-content-strategy/Content%20roadmap.md) (lines 154, 157)
- **Optimize vs create:** the California post's action is "KEEP → REFRESH (make it truly California-specific: Bay Area data, LA rebuilds); no more city pages", P3. — [Optimize vs create.md](/home/user/quotr/geo-brain/05-content-strategy/Optimize%20vs%20create.md) (line 430)
- **Top-of-funnel strategy:**
  - LA-rebuild and California costs form a TOFU cluster (R-21, R-55).
  - Line-item cost guides (LA rebuild, ADU) are rated "Grow" and "High (Quotr's numbers)".
  - — [Top-of-funnel strategy.md](/home/user/quotr/geo-brain/05-content-strategy/Top-of-funnel%20strategy.md) (lines 119, 188)
- **What went wrong:** "Hold off on more city pages until the hub exists." — [What went wrong.md](/home/user/quotr/geo-brain/02-current-state/What%20went%20wrong.md) (line 367)
- **Roadmap items (all `status: planned`):**
  - **R-09** How to import from China for a US project. Nov 2026, P1. Targets L-118 and L-122 Foshan. Angle: "Quotr's Foshan and Guangdong sourcing practice … lead times (about 90 days; TO CONFIRM)". — [R-09](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-09%20How%20to%20import%20building%20materials%20from%20China%20for%20a%20US%20project.md)
  - **R-19** Factory-Direct vs US Dealer Price Index Q4 2026. Dec 2026, P1. Angle: "Procurement quotes vs local dealer quotes … (data TO CONFIRM)". **R-51** is the Q1 2027 edition. — [R-19](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-19%20Factory-Direct%20vs%20US%20Dealer%20Price%20Index,%20Q4%202026.md); [R-51](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-51%20Factory-Direct%20vs%20US%20Dealer%20Price%20Index,%20Q1%202027.md)
  - **R-20** landed-cost (DDP) calculator. Dec 2026, P1. "Quotr's freight and duty model". — [R-20](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-20%20Free%20landed-cost%20(DDP)%20calculator%20for%20imported%20cabinets.md)
  - **R-21** Cost to rebuild a house in LA after the fires: a line-item example. Dec 2026, P1, T47. Angle: the "Fast Cost Estimation (Residential LA Fire Rebuilding)" sample plus the FireTips app (Feb 2025). — [R-21](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-21%20Cost%20to%20rebuild%20a%20house%20in%20Los%20Angeles%20after%20the%20fires%20(2026).md)
  - **R-29** What tariffs add to one house. Jan 2027. National, not regional. — [R-29](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-29%20What%20tariffs%20add%20to%20one%20house%20-%20a%20line-item%20example%20(2026).md)
  - **R-31** Is it still worth importing after tariffs. Jan 2027, P1. "honest about when local supply wins". — [R-31](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-31%20Is%20it%20still%20worth%20importing%20building%20materials%20after%20tariffs.md)
  - **R-38** Building material lead times, monthly. Jan 2027, P2. From procurement order data (TO CONFIRM). — [R-38](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-38%20Building%20material%20lead%20times,%20monthly.md)
  - **R-40** Residential and Multifamily Cost per Sq Ft by Trade, H2 2026 (from Quotr Service estimates). Feb 2027, P1. Targets L-131 and L-132 (California). From aggregated Service jobs (TO CONFIRM). — [R-40](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-40%20Residential%20and%20Multifamily%20Construction%20Cost%20per%20Sq%20Ft%20by%20Trade.md)
  - **R-55** California residential build costs 2026, by finish level (Bay Area data). Mar 2027, P2. Targets L-132 and L-133. Angle: "Bay Area procurement projects and Quotr estimates (TO CONFIRM)". — [R-55](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-55%20California%20residential%20build%20costs%202026.md)
- **Off-site plan:** "Local angle: the LA fire-rebuild cost guide (R-21) and FireTips history for California outlets." — [Off-site earned media plan.md](/home/user/quotr/geo-brain/05-content-strategy/Off-site%20earned%20media%20plan.md) (line 221)
- **Geography research (2026-11-06), recommendations and status labels:**
  - **Legitimacy test:** a geo page is justified only if at least 2 of 3 hold: rules differ, prices differ materially, Quotr has local first-party data.
  - California passes all three. Texas passes 2 but should wait for "≥10–20 TX estimates". Florida passes "on recall only".
  - Plan: "one national hub plus 7–9 geo spokes in year 1, not 40 metro pages".
  - **Do not build:** "'[Trade] estimating software in [City]' or 'AI takeoff in [State]' matrices. The product is identical everywhere." Also no "Construction estimating services in [City]" doorway pages. All labeled [J] (judgment).
  - **Thin-page risk list:** any city page without Quotr first-party numbers; Texas before Quotr has TX estimates; trade × metro matrices; "Estimating services in [state]" beyond California.
  - — [cross_us_geography_index.md §5, §8, §9](/home/user/quotr/research_notes/Quotr%20ICP%20psychology%20and%20GEO%20system/cross_us_geography_index.md)
- **Contract review verdicts (Likely / Known policy):**
  - **Run:** state cost-data pages (/data/costs/{state}/ for CA, TX, FL, then NC, GA, AZ); metro factory-direct vs dealer pages "where data exists" (Bay Area now); one landed-cost-by-US-gateway hub; 24 regional tracking prompts.
  - **Avoid:** "/construction-estimating-software/{state}/" ("product is identical in every state, which is the doorway pattern"); "{Trade} estimating services in {city}" ("service is remote"); a 23 × 50 trade × state grid; "Tariffs in {state}"; Google Business Profile (online-only businesses are ineligible); CA/AU/UK hreflang versions.
  - **Three gates before any regional page:** (1) is the "costs by US zip code" database Quotr's own data or licensed; (2) does Procurement deliver outside California; (3) which HQ is correct.
  - — [Quotr GEO playbook and contract review report](/home/user/quotr/reports/Quotr%20GEO%20playbook%20and%20contract%20review.md) (lines 128, 216–250)
- **Content OS workbook ("Regional GEO" sheet):** "Localize research only where verified regional evidence and buyer intent justify distinct pages."
  - Markets: Bay Area P1, Los Angeles P1, California P1, Florida P2, Spanish pilot. All "Research needed".
  - The Article Pipeline holds 195 articles: 91 Industry analysis, 52 Competitor, **26 Regional GEO**, 13 Original research, 13 Benchmark.
  - Regional examples: ART-003 (three Bay Area factory-direct homes, drafted), ART-033 California ADU cost by region, ART-057 Bay Area custom home $/sq ft, ART-078 California vs Florida costs, ART-117 Florida hurricane-code windows, ART-093/138/183 Spanish pages.
  - — [Quotr_Intelligence_OS_v2.xlsx, sheets "Regional GEO" and "Article Pipeline"](/home/user/quotr/content-os/Quotr_Intelligence_OS_v2.xlsx)
- **The engagement proposal (13 Nov 2026) names "Bay Area / LA / California / Florida".** These markets are a consultant hypothesis, not Quotr's request: "Leanid proposed (not Quotr)". — [content plan Dec 1–4](/home/user/Quotr-GEO-AEO/content/plans/2026-12-01-content-plan-dec-1-4.md) (line 12); [internal_context_and_proposal.md](/home/user/quotr/research_notes/Quotr%20GEO%20playbook%20and%20contract%20review/internal_context_and_proposal.md)
- **gtm-flywheel `location_service` page type:**
  - Title "Construction Estimating Services in {label} (2026)", blocks include `local_cost_context`, `states_served`, `sample_project_price`; schema `[Service, LocalBusiness, FAQPage]`. — [page_types.yaml](/home/user/Quotr-GEO-AEO/gtm-flywheel/config/page_types.yaml) (lines 74–83)
  - The ICP graph's service-buyer flow says "Service pages by trade and state: human-led, California-based, every state served listed". Its gap note says "No location service pages beyond California, though ads already target CA, TX and FL (p.49)". The channel is rated "promising" (level: assumed). — [icp_graph.yaml](/home/user/Quotr-GEO-AEO/gtm-flywheel/knowledge-graph/icp_graph.yaml) (lines 137–151, 557)
- **Seven California/LA articles are drafted in the content repo,** all `draft: true` with pubDate 2026-12-15:
  - adu-construction-cost-california (A-11)
  - california-construction-labor-cost-by-trade (A-14)
  - california-construction-law-changes (A-20)
  - california-home-electrification-cost (A-19)
  - duplex-townhome-construction-estimating-california (A-16)
  - title-24-compliance-cost-estimating (A-12)
  - los-angeles-fire-rebuild-estimating (A-36)
  - The LA draft's method line reads: "No Quotr customer or project data." — [content/articles](/home/user/Quotr-GEO-AEO/content/articles/); [los-angeles-fire-rebuild-estimating.md](/home/user/Quotr-GEO-AEO/content/articles/los-angeles-fire-rebuild-estimating.md)
- **Predictive proof run:** the A-36 (LA rebuild) evidence pack has "30-odd claims from lytemods.com, a steel-home vendor's marketing page … should be rejected", and "0 of 111 claims is verified". — [Proof run 2026-12-01.md](/home/user/Quotr-GEO-AEO/predictive-engine/docs/Proof%20run%202026-12-01.md) (lines ~140–150)

### Inferences
- **On "use case × trade × place" pages:** the vault strategy, the geography research and the contract review all say not to build them. The tooling (`location_service` page type, ICP-graph flow, Content OS regional pillar) still leaves room for state service pages and four regional markets. That tension should be resolved explicitly.
- **The planned California drafts use public data only,** so they fail the "Quotr has local first-party data" leg of the internal legitimacy test until Quotr's Bay Area or LA numbers are added.

### Gaps
- The GTM doc page that says "ads already target CA, TX and FL" (p.49) is not in either repo, so ad geo-targeting and its performance cannot be checked.

## 4. Where are Quotr's customers, team, factories and procurement deliveries (confirmed vs TO CONFIRM)?

### Takeaway
The only geography Quotr can prove is the San Francisco Bay Area (HQ, procurement projects, a homebuilder customer) and California generally (an inspection customer in Santa Rosa; LA rebuild work). Named customers also sit in **Greenwood, SC** and **Raleigh, NC**. Prospect calls in Nov 2026 came from the Chicago area (after Chicago Build) and from abroad. The procurement delivery area, HQ city, factory count and lead time are all still **TO CONFIRM**. No internal data shows customers by state.

### Cited Findings
- **HQ (TO CONFIRM, Low; open question Q-01, claim CLM-044 still-conflicting):**
  - Legal entity FLOZ Inc. (Delaware), registered office "495 27th Ave Unit 8, San Francisco, CA 94121" (High for the legal address).
  - Headquarters city conflicts: San Francisco (/terms, PitchBook, blog boilerplate) vs Berkeley (/disambiguation/: "The company is based in Berkeley, California").
  - — [Entity fact sheet.md](/home/user/quotr/geo-brain/00-quotr/Entity%20fact%20sheet.md) (lines 44–46); [Q-01](/home/user/quotr/geo-brain/00-quotr/open-questions/Q-01%20Headquarters.md); [CLM-044](/home/user/quotr/geo-brain/00-quotr/claims/CLM-044%20Headquarters%20city.md); [quotr-disambiguation.txt snapshot](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-disambiguation.txt)
- **Team and memberships:**
  - Founders tied to UC Berkeley; Berkeley SkyDeck Batch 19 (High).
  - Memberships: BIA Bay Area, Modular Building Institute and Procore network slug "floz-berkeley". Current BIA/MBI membership is TO CONFIRM.
  - — [Entity fact sheet.md](/home/user/quotr/geo-brain/00-quotr/Entity%20fact%20sheet.md) (lines 48–56, 94)
- **Procurement delivery area (TO CONFIRM; Q-11 open; CLM-050 "still-conflicting"):** the same 2026-12-01 page says both:
  - "Final-mile delivery to your CA jobsite"
  - FAQ "Can you supply to states outside California? Yes — we work with builders and developers across the US. Most of our completed projects have been in the Bay Area but our door to door pricing delivers to any US port or jobsite, coast to coast."
  - The page header reads "Project material sourcing · Bay Area & beyond". The homepage repeats "Final-mile delivery to your CA jobsite".
  - — [quotr-procurement.txt snapshot](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-procurement.txt) (lines 31, 95, 182–183); [quotr-home.txt](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-home.txt) (line 132); [Q-11](/home/user/quotr/geo-brain/00-quotr/open-questions/Q-11%20Delivery%20area.md); [CLM-050](/home/user/quotr/geo-brain/00-quotr/claims/CLM-050%20Procurement%20delivery%20area.md)
- **The delivery question is also open in the content repo:** "Where does Procurement deliver: California only, anywhere in the US, or outside the US?" — [demand-intelligence/data/claims.json](/home/user/Quotr-GEO-AEO/demand-intelligence/data/claims.json)
- **Logistics chain (CLM-013, in-review, High, matches live):**
  - "export packing, ocean freight, US customs clearance, and delivery to your jobsite"
  - Steps: "Export crating & ocean freight to US port", then "US delivery: Port or jobsite"
  - No named US port of entry and no US warehouse appears anywhere in either repo.
  - — [CLM-013](/home/user/quotr/geo-brain/00-quotr/claims/CLM-013%20Procurement%20is%20factory-direct%20and%20door%20to%20door.md); [quotr-procurement.txt](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-procurement.txt)
- **Factories (TO CONFIRM, Low; CLM-047):**
  - Homepage: "50+ audited manufacturers in Foshan & Guangdong"
  - Elsewhere: "220+ vetted factories in China" and "220+ incl. 30+ audited"
  - Procurement FAQ: "our own QC team on the ground in China"
  - — [CLM-047](/home/user/quotr/geo-brain/00-quotr/claims/CLM-047%20Factory%20network%20size.md); [quotr-procurement.txt](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-procurement.txt)
- **Lead time (TO CONFIRM; CLM-054 "not-found" on live pages):** "about 90 days" comes from indexed copy only. The live page says "Quote in 3–5 days". — [CLM-054](/home/user/quotr/geo-brain/00-quotr/claims/CLM-054%20Procurement%20lead%20time%2090%20days.md); [quotr-procurement.txt](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-procurement.txt)
- **Procurement projects: all in the Bay Area, all "Quotr reports…", Medium.**
  - Saratoga (Myren Dr) $97,000 vs $187K–$218K "Bay Area market price"
  - Monte Sereno (Stratford Ct) $108,290 vs $195K–$245K
  - Hillsborough (Skyfarm Dr) $30,437 vs $58K–$76K
  - Page text: "Five completed procurement engagements for GCs and developers across the San Francisco Bay Area". Totals: "$354K+ … 5 projects", "$396K–626K savings vs Bay Area dealers".
  - The totals do not reconcile (they imply 53–64%), and the cards show "Client saved ~$0".
  - — [Entity fact sheet.md](/home/user/quotr/geo-brain/00-quotr/Entity%20fact%20sheet.md) (line 82); [CLM-019](/home/user/quotr/geo-brain/00-quotr/claims/CLM-019%20Saratoga%20project%20price.md); [Optimize vs create.md](/home/user/quotr/geo-brain/05-content-strategy/Optimize%20vs%20create.md) (fact rows 3–5); [quotr-procurement.txt](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-procurement.txt)
- **Case-study customer locations, as Quotr lists them on /case-studies/ (2026-12-01):**
  - "Lender services · Santa Rosa, CA"
  - "Homebuilder · San Francisco Bay Area" (~100 active projects)
  - "Modular Manufacturer · Greenwood, SC"
  - "Commercial General Contractor · Raleigh, NC"
  - The electrical subcontractor case (RL Electric) shows **no location**.
  - — [quotr-case-studies.txt](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-case-studies.txt) (lines ~40–60)
- **LA footprint (Confirmed / claim CLM-022):**
  - FireTips, a free LA fire-rebuild app (Feb 2025)
  - A paid EIN Presswire release, "Quotr Launches LA-focused App…", syndicated on local TV business pages
  - A "Fast Cost Estimation (Residential LA Fire Rebuilding)" sample on /service/
  - — [CLM-022](/home/user/quotr/geo-brain/00-quotr/claims/CLM-022%20FireTips%20launch.md); [Entity fact sheet.md](/home/user/quotr/geo-brain/00-quotr/Entity%20fact%20sheet.md) (line 96)
- **Events:**
  - Dallas Build Expo 2026 recap post (published 2026-04-28; action keep). — [BP-07](/home/user/quotr/geo-brain/02-current-state/articles/BP-07%20dallas%20build%20expo%202026%20recap.md)
  - RE:Forge SF 2026 recap. — [BP-09](/home/user/quotr/geo-brain/02-current-state/articles/)
  - Several Nov 2026 prospect meetings were Chicago Build leads.
  - The CEO's Oct 2026 auto-reply said Quotr was "invited by the Japanese Government to showcase our technology". — [internal_context_and_proposal.md](/home/user/quotr/research_notes/Quotr%20GEO%20playbook%20and%20contract%20review/internal_context_and_proposal.md) (line 141)
- **Sales-call geography:** the demand-intelligence file holds 73 meeting records. Place mentions:
  - several Chicago-area prospects (drywall/framing, rebar estimating, residential concrete), largely after Chicago Build
  - an India fit-out QS
  - a Saudi Arabia GC
  - a Canadian plumbing firm
  - a partner call on "European market fit"
  - No California-specific prospect could be identified from the metadata.
  - Names are deliberately left out here. — [demand-intelligence/data/meetings.json](/home/user/Quotr-GEO-AEO/demand-intelligence/data/meetings.json); [demand-intelligence/README.md](/home/user/Quotr-GEO-AEO/demand-intelligence/README.md)
- **Billing analytics (283 trials since 2026-06-01) are split only by email type, trade and plan. There is no geography column.** — [ICP trends from billing and GEO.md](/home/user/quotr/geo-brain/08-action-plan/ICP%20trends%20from%20billing%20and%20GEO.md)
- **Stated gaps:**
  - "No Quotr customer-location data were available to check where current users are." — [cross_us_geography_index.md §8 Gaps](/home/user/quotr/research_notes/Quotr%20ICP%20psychology%20and%20GEO%20system/cross_us_geography_index.md)
  - The contract research says to "confirm … where Quotr's paying customers and inbound leads actually come from (states, Canada/international?) before committing local content". — [internal_context_and_proposal.md](/home/user/quotr/research_notes/Quotr%20GEO%20playbook%20and%20contract%20review/internal_context_and_proposal.md)
- **Audience (TO CONFIRM; Q-26 open):** "residential … single-family and multi-family" vs "commercial general contractors … development funds". — [Q-26](/home/user/quotr/geo-brain/00-quotr/open-questions/Q-26%20Primary%20audience.md)
- `content/confidential/` exists in the content repo and is git-ignored. It was not opened.

### Inferences
- **Proof is Bay Area–heavy, but demand evidence is spread out.** The pipeline has Chicago, the Carolinas, Texas (expo) and international leads, so "California-only" geo content would not match where recent prospects came from. The evidence is too thin (no counts by state) to choose other states.
- **Until Q-11 is answered,** any non-California procurement page (Texas, Florida, Houston port) would rest on an unconfirmed claim.

### Gaps
- There is no breakdown of customers, trials, leads or Service jobs by state.
- No US port of entry or warehouse is documented.
- Whether international (Canada, Saudi, India, Europe, Japan) is in scope for 2027 is not recorded.

## 5. Which live blog posts are location-specific, and what is their recommended action and performance?

### Takeaway
Only one live post is a location page: BP-84, /blog/construction-estimating-services-california/. It has never been tested, cited or read, and the action is "update: make it truly Californian or merge". Other place-tied posts are event recaps (Dallas, SF) and a China sourcing post (CBD Fair). No performance data (GSC, GA4) exists for any of them.

### Cited Findings
- **BP-84 Construction estimating services California** (published 2026-08-14; format "location service post"; BOFU):
  - Health 60/100 (fair), `ai_cited: false`, web search "Not checked", action **update**, priority medium, refresh rank 72, status todo.
  - One-line verdict: "California location page that nobody has read, searched for or tested. Make it genuinely Californian with Quotr's LA fire-rebuild material, or fold it into the outsource post."
  - Steps: add an LA fire-rebuild section, add California code/labor sections with primary sources, use a "how to choose" checklist instead of a self-ranked list. "Do not state a headquarters city until Q-01 is answered", "Do not create more city pages". The fallback is a 301 to BP-82 outsource-construction-estimating.
  - — [BP-84](/home/user/quotr/geo-brain/02-current-state/articles/BP-84%20construction%20estimating%20services%20california.md)
- **BP-84 origin:** after the consultant's earlier advice, a Quotr marketer "published a California 'top 7' geo listicle; performance not yet checked" (meeting of Sep 25). — [internal_context_and_proposal.md](/home/user/quotr/research_notes/Quotr%20GEO%20playbook%20and%20contract%20review/internal_context_and_proposal.md) (line 139)
- **Optimize vs create:** "KEEP → REFRESH … no more city pages", P3. — [Optimize vs create.md](/home/user/quotr/geo-brain/05-content-strategy/Optimize%20vs%20create.md) (line 430)
- **Other place-tied posts:**
  - BP-07 Dallas Build Expo 2026 recap (health 57, keep, ok)
  - BP-09 RE:Forge SF 2026 recap (keep)
  - BP-88 Sourcing building materials China CBD Fair 2026 (health 50, **rewrite**, priority high)
  - BP-41 data-center MEP estimating (a "corridor" topic; health 60, update, low)
  - — [articles folder](/home/user/quotr/geo-brain/02-current-state/articles/)
- **firetips.quotr.io:** free LA fire-rebuild app on the old domain. Action: REDIRECT, or link it from the LA rebuild guide (TO CONFIRM), P2, L-134 (T47). — [Optimize vs create.md](/home/user/quotr/geo-brain/05-content-strategy/Optimize%20vs%20create.md) (line 314)
- **The blog health audit had "no Search Console data".** The search tool ran out after 36 posts. — [Blog health audit.md](/home/user/quotr/geo-brain/02-current-state/Blog%20health%20audit.md) (line 31)

### Inferences
- The one real-world test of a state-variation page produced no measurable outcome. The vault treats it as an asset to deepen with LA and Bay Area substance, not as a template to copy.

### Gaps
- BP-84's live text, title and byline were never captured.
- It has no traffic data and no AI test (E-075 untested).

## 6. Does the GEO-AEO repo hold geographic data, signals or a geo dimension in its models? Is there Search Console or analytics data by country or region?

### Takeaway
Yes, but only for California. The predictive engine is hard-set to `state_focus: CA`. Its geographic feeds are:
- Census BPS permits for nine CA counties
- SF and LA city permit feeds
- CSLB license and TECH Clean heat-pump data by CA county
- FEMA, CAL FIRE and USGS for CA
- the FAIR Plan by county/ZIP

Predictions carry a `geography` field (CA or US). Tariff signals come from the Federal Register and are national. No port or shipping data is wired in. No real Search Console, GA4 or Bing export exists in either repo, only templates and demo fixtures, so there is no country/region traffic breakdown.

### Cited Findings
- **`state_focus: CA  # California focus (subcontractors and residential builders)`** — [settings.yaml](/home/user/Quotr-GEO-AEO/predictive-engine/config/settings.yaml) (line 5)
- **Geo sources in the predictive engine:**
  - `census-bps`: county monthly, enabled, verified, counties Los Angeles, Orange, Riverside, San Bernardino, San Diego, Santa Clara, Alameda, Sacramento, San Francisco ("BPS counts permits AUTHORIZED, NOT applications")
  - `datasf-permits-*` (geo "San Francisco, CA")
  - `la-permits` (LADBS, "Los Angeles, CA")
  - `sam-gov` (place of performance CA)
  - `openfema` (CA)
  - `cal-fire`
  - `regulatory-pages` (California BSC, DIR, HCD, Caltrans)
  - `techclean-installs` (heat-pump installs per CA county)
  - `cslb-licensees` (by classification and county)
  - `fair-plan-pif` (policies by county/ZIP)
  - `usgs-earthquakes` (California)
  - `leginfo-pubinfo` (CA legislature; not integrated)
  - `federal-register` (national tariff/energy rules)
  - — [sources.yaml](/home/user/Quotr-GEO-AEO/predictive-engine/config/sources.yaml) (lines 66–94, 95–243, 454–538, 642–695)
- **Prediction records** include `geography`, taken "from the signals, else `US-<state_focus>`". The README notes "33 dated California events". — [prediction-evaluation.md](/home/user/Quotr-GEO-AEO/predictive-engine/docs/prediction-evaluation.md) (lines 51, 298); [predictive-engine README](/home/user/Quotr-GEO-AEO/predictive-engine/README.md) (line 6)
- **Live status (2026-12-01):**
  - OpenFEMA: 2 California declarations since 2026-08-03. USGS: 3 California events M4.5+.
  - DataSF: two >100-unit SF filings fired a signal.
  - 22 predictions logged; 0 produced; hit rate blank.
  - — [Proof run 2026-12-01.md](/home/user/Quotr-GEO-AEO/predictive-engine/docs/Proof%20run%202026-12-01.md); [source-readiness-2026-12-01.md](/home/user/Quotr-GEO-AEO/predictive-engine/docs/source-readiness-2026-12-01.md)
- **Search Console and Trends are manual imports** (`var/imports/gsc/*.csv`, columns query, date, impressions; no country column in the spec). The readiness code reports "no Search Console export". Only `gtm-flywheel/templates/gsc_pages_example.csv`, a test fixture, and `predictive-engine/src/quotr_pe/fixtures/demo/imports/gsc/gsc_demo_export.csv` exist. — [sources.yaml first-party-csv](/home/user/Quotr-GEO-AEO/predictive-engine/config/sources.yaml) (lines 332–360); [orchestration/config.yaml](/home/user/Quotr-GEO-AEO/orchestration/config.yaml)
- The vault tracking spec notes that GSC's Generative AI performance report gives AI Overview/AI Mode impressions "by page, country and date". It has not been set up (Q-49 open). — [Tracking set.md](/home/user/quotr/geo-brain/04-prompt-library/Tracking%20set.md) (line 171); [Q-49](/home/user/quotr/geo-brain/00-quotr/open-questions/)
- **Orchestration** tags calendar items geography = "California" when the title matches California/LA/Bay Area, otherwise "US". Rows read a "Region" column (default "US"). — [orchestration/intel/streams.py](/home/user/Quotr-GEO-AEO/orchestration/intel/streams.py)
- **Research engine discovery** proposes a "California public electrical bid-set census" (≥30 CA public agencies, Dec 2026–Feb 2027). Its own caveat: "California public work may skew commercial and institutional". — [internal-data-benchmarks.json](/home/user/Quotr-GEO-AEO/research_notes/Quotr%20research%20engine%20discovery%202026-12/internal-data-benchmarks.json)
- **Competitor market map:** California estimating-service firms with local addresses, for example California Estimation (Fresno), plus Orange County/Inland Empire firms. These are local competitors for "estimating services California". — [services_r2.md](/home/user/Quotr-GEO-AEO/research_notes/Quotr%20competitive%20market%20map/round2/services_r2.md) (lines 57, 72, 204)
- **US-wide state/metro index (2026-11-06), PROVISIONAL:**
  - Census and BLS hosts were unreachable, so tiers are judgment.
  - Tier 1: CA, TX, FL, with estimator pools of 25,850 / 20,240 / 14,150 (May 2023) and 2025 permits of 103,856 / 210,217 / 178,297 units.
  - Seven named segments: Bay Area; LA rebuild; Texas Triangle; data-center corridor; Florida; Carolinas/Southeast; Northeast and Pacific NW.
  - "LA, SF–Oakland, San Jose far ahead for procurement."
  - Quotr-fit uses "first-party projects in metro; port proximity; delivery coverage".
  - — [cross_us_geography_index.md §7](/home/user/quotr/research_notes/Quotr%20ICP%20psychology%20and%20GEO%20system/cross_us_geography_index.md)

### Inferences
- The signal machinery already supports California county-level "live event" pages (permits, fires, rules). Extending it to Texas or Florida means adding counties to `census-bps` and new state feeds. That is a configuration and adapter job, not a redesign.
- Without GSC or GA4 exports, nobody can say whether quotr.ai already gets regional or international traffic.

### Gaps
- There are no GSC, GA4, Bing or Cloudflare exports in either repo.
- No port, TEU or drayage feed exists (the geography index lists port statistics as unverified).

## 7. What proprietary data could Quotr credibly publish by geography?

### Takeaway
The candidates are all **TO CONFIRM** and depend on Quotr approving data release (Q-14, Q-57 open). In rough order of how real the data is today:
1. **Bay Area factory-direct vs dealer finish prices.** Five projects exist; the numbers need a fix.
2. **LA fire-rebuild line-item estimate.** A sample exists.
3. **Cost per sq ft by trade and project type from Service estimates**, split by region only if job counts allow.
4. **Landed cost and lead time by US port/region** from procurement orders.
5. **"Average costs by US zip code" from the Software database.** Ownership or licensing is unknown, and publishing may be barred.

### Cited Findings
- **Bay Area procurement data:**
  - 3 published cards with door-to-door price vs "Bay Area market price"; 5 projects total.
  - Prerequisites: fix the "~$0" display bug and the totals that do not reconcile.
  - The fact sheet suggests one canonical line: "Across the projects shown, clients paid 40–55% less than Bay Area dealer pricing" (TO CONFIRM).
  - — [Optimize vs create.md](/home/user/quotr/geo-brain/05-content-strategy/Optimize%20vs%20create.md) (rows 3–4); [Entity fact sheet.md](/home/user/quotr/geo-brain/00-quotr/Entity%20fact%20sheet.md) (line 198)
- **Price index:** "Factory-Direct vs US Dealer Price Index" (quarterly; "Procurement quotes vs local dealer quotes (TO CONFIRM)"). The contract plan says: "Other metros only with at least 5 procurement quotes or 10 Service estimates". — [Content priorities.md](/home/user/quotr/geo-brain/05-content-strategy/Content%20priorities.md) (line 142); [contract review report](/home/user/quotr/reports/Quotr%20GEO%20playbook%20and%20contract%20review.md)
- **Service estimates:**
  - "Residential and Multifamily Construction Cost per Sq Ft by Trade, H2 2026 (from Quotr Service estimates)", twice a year.
  - Q-57 asks for "cost per sq ft by trade and by project type … How many jobs and what date range". It is open.
  - The volume claim "$1.2B+ … 300+ projects a month" is Low confidence with no method.
  - — [R-40](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-40%20Residential%20and%20Multifamily%20Construction%20Cost%20per%20Sq%20Ft%20by%20Trade.md); [Q-57](/home/user/quotr/geo-brain/00-quotr/open-questions/Q-57%20Service%20job%20data%20for%20original%20research.md); [Entity fact sheet.md](/home/user/quotr/geo-brain/00-quotr/Entity%20fact%20sheet.md) (line 87)
- **Gate on state estimates:** the geography research requires "≥10–20 TX estimates" before a Texas spoke. Its data-request list includes "Number of Quotr estimates by state, especially Texas and Florida". — [cross_us_geography_index.md §8](/home/user/quotr/research_notes/Quotr%20ICP%20psychology%20and%20GEO%20system/cross_us_geography_index.md); [Quotr ICP psychology and GEO system report](/home/user/quotr/reports/Quotr%20ICP%20psychology%20and%20GEO%20system.md) (line 516)
- **Lead times and landed cost:**
  - "Building material lead times, monthly" from procurement orders (TO CONFIRM). — [R-38](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-38%20Building%20material%20lead%20times,%20monthly.md)
  - The landed-cost calculator uses "Quotr's freight and duty model". — [R-20](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-20%20Free%20landed-cost%20(DDP)%20calculator%20for%20imported%20cabinets.md)
  - Proposed hub: "Landed cost by US gateway: LA/Long Beach, Oakland, Seattle–Tacoma, Houston, Savannah and NY/NJ … Per-port pages only with real shipments". — [contract review report](/home/user/quotr/reports/Quotr%20GEO%20playbook%20and%20contract%20review.md)
- **Zip-code database:**
  - Live /software/: "Use your cost database or Quotr's average costs by US zip code." — [quotr-software.txt snapshot](/home/user/quotr/research_notes/source-snapshots/2026-12-01/quotr-software.txt) (line 225)
  - The fact sheet marks this "TO CONFIRM with Quotr". — [Entity fact sheet.md](/home/user/quotr/geo-brain/00-quotr/Entity%20fact%20sheet.md) (line 259)
  - The contract review's first gate asks whether the data is "its own data or licensed? If licensed, publishing it may breach the license and would be commodity content."
- **Data permissions (Q-14 open):** "can aggregated project and price data be published (for a price index), and can supplier names appear?" — [Q-14](/home/user/quotr/geo-brain/00-quotr/open-questions/Q-14%20Data.md)
- **LA rebuild:** the "Fast Cost Estimation (Residential LA Fire Rebuilding)" sample and FireTips history. The roadmap needs the "LA estimate anonymized". — [R-21](/home/user/quotr/geo-brain/05-content-strategy/roadmap/R-21%20Cost%20to%20rebuild%20a%20house%20in%20Los%20Angeles%20after%20the%20fires%20(2026).md); [Content roadmap.md](/home/user/quotr/geo-brain/05-content-strategy/Content%20roadmap.md) (line 154)

### Inferences
- **Credible today, after fixes and sign-off:** Bay Area finish-price comparisons and an LA rebuild line-item example. Everything else, including any Texas or Florida number, depends on job or quote counts by state that nobody inside the repos has seen.
- **Every geo-data path favors "cost or price by place" pages over "use case for trade in place" pages.** The latter have no place-specific Quotr data behind them; the product is the same everywhere.

### Gaps
- There are no counts of Service jobs, procurement quotes or deliveries by state, metro or port.
- It is unknown whether the zip-code cost database is Quotr's own or licensed.
- It is unknown whether customers permit aggregate publication.
