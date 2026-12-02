# Localize the data, never the product

**Recommendation: yes to geography, no to the "X use case for Y trade in Z place" grid.** Quotr should run geographic content only where the answer itself changes by place and Quotr holds proof from that place. That means cost and price by place, landed cost and lead time by US port, code rules that change what a buyer can install, and event-driven demand. A page like "AI takeoff for drywall subs in Texas" fails on all three tests. The product is the same in every state. No test shows AI engines changing software recommendations by state. And Google names city and region pages that "funnel users to one page" as doorway abuse ([Google](https://developers.google.com/search/docs/essentials/spam-policies)). The geography Quotr can prove today is narrow: the **San Francisco Bay Area** (five procurement projects, HQ, a homebuilder customer) and **Los Angeles** (the fire-rebuild sample estimate and the FireTips app). So the first wave is **3 pages plus 1 refresh, all in California**: the LA fire-rebuild cost guide, the Bay Area factory-direct vs dealer price page, one national landed-cost hub with a section per port, and a fix or merge of the one live California page. Texas, Florida and the Carolinas wait for three gates: where Procurement delivers, whether Quotr can publish its job data, and how many Quotr jobs exist per state. Today **14 of 282 prompts** in the library name a place, **no** prompt pairs a trade with a state, and **no** AI test has compared a located run with a non-located one. The next concrete action is to send Quotr a five-item data request this week and, in parallel, run a 3-state located test on 30 prompts before any non-California page is briefed.

## Location changes AI answers for "who to call", not for "which software"

**Known.** ChatGPT search uses approximate location from the user's IP address (country, state or city) and may use saved memories when it rewrites a prompt into search queries ([OpenAI](https://help.openai.com/en/articles/9237897-chatgpt-search)). Precise device location is off by default. Google shows "From your internet address" when it estimates location from IP ([Google](https://support.google.com/websearch/answer/179386?hl=en-GB)). Perplexity's API accepts a user location by country, region and city ([Perplexity](https://docs.perplexity.ai/guides/user-location-filter-guide)). Google confirms that AI Overviews and AI Mode fan one prompt out into "a set of concurrent, related queries" ([Google](https://developers.google.com/search/docs/appearance/ai-features)).

**Known, but for consumer queries only.** For "find a business" prompts, localization is very strong. In a Stacker and Scrunch panel, ChatGPT business lists from two cities shared **under 2%** of names, and **96%** of recommended businesses were in the user's state. Google AI Overviews run from two different cities shared **4%** of results ([Stacker](https://stacker.com/blog/ai-citations-have-a-local-bias.-heres-what-that-means-for-distribution)). The same study found national-brand categories (banking, groceries, flu shots) got national answers. When a prompt names a place, Google cites a source from that place about **80%** of the time (same source; vendor data, grade C). In a general survey, **16%** of AI prompts were explicitly location-based ([Search Engine Land](https://searchengineland.com/how-real-people-actually-prompt-ai-geo-479731)). No B2B or construction figure exists.

**Likely.** AI takeoff and estimating software is a national SaaS category, so it should behave like the national-brand categories: the same brand list everywhere. The contract review found the same thing when it searched for state-specific estimating software and got only national listicles ([[Quotr GEO playbook and contract review]]). The one counter-signal is weak but worth testing: on non-local ChatGPT prompts, **13%** of citations came from the user's state against **4.5%** by chance ([Stacker](https://stacker.com/blog/ai-citations-have-a-local-bias.-heres-what-that-means-for-distribution)). That suggests local sources get a small lift even when nobody types a place. It does not suggest a state software page would help.

**Likely.** Procurement prompts are where location bites for Quotr. "Where to buy cabinets factory-direct" has a jobsite, a port and a delivery cost behind it. ChatGPT may rewrite that prompt with the user's state even if they never type it. This is inferred from OpenAI's own restaurant example, not tested for B2B.

**Quotr's own tests agree.** Only one AI test so far named a US place. On S12 (LA fire-rebuild cost, tracking T47), Quotr was absent. The answer cited Bloomberg and four local LA contractors, even though Quotr sells a "Fast Cost Estimation (Residential LA Fire Rebuilding)" sample ([[2026-09-25 Perplexity S12]]). On C14 ("where can US contractors buy … factory direct"), the engine named eight regional factory-direct dealers and not Quotr ([[2026-09-25 Perplexity C14]]). Quotr was named only on S6, a prompt worded like Quotr's own copy ([[2026-09-25 Perplexity S6]]). All 64 runs are single Perplexity API runs from September 2026, with no location setting. The tracking protocol fixes location at "US" only ([[Tracking set]]). The pattern is clear: **when a prompt names a place, local providers and place-specific pages win, and a generic brand page does not**.

**Unknown.** How Gemini, Claude, Copilot and Grok use location. Whether a national prompt gets expanded into state sub-queries, or the reverse. Whether "cost in [state]" prompts cite RSMeans, Fixr or government data. None of these has a measured answer.

## Google allows place pages only when each one carries its own facts

**Known.** Google's spam policy lists "multiple domain names or pages targeted at specific regions or cities that funnel users to one page" as doorway abuse. It also lists "substantially similar pages that are closer to search results than a clearly defined, browseable hierarchy" ([Google](https://developers.google.com/search/docs/essentials/spam-policies)). Scaled content abuse applies "no matter how it's created", and its examples include generative AI pages "without adding value for users" (same source). Google's AI-features guidance adds a newer clause: building separate pages for fan-out variations "primarily to manipulate rankings or generative AI responses" breaks the scaled content policy. It also says no special schema, AI text files or "AEO/GEO hacks" are needed ([Google](https://developers.google.com/search/docs/appearance/ai-features)).

**Likely.** A set of "AI takeoff for [trade] in [state]" pages matches both clauses word for word. A 23-trade × 50-state grid would be 1,150 near-identical URLs. Even 30 such pages is risky: one practitioner test of 30 city pages at **99.4%** average similarity got **zero** indexed after six months ([Merigaud](https://dylan.merigaud.com/blog/thirty-pages-google-indexed-zero)). That is one anecdote (grade D), but every source points the same way. Thin place pages usually just never get indexed. A true penalty would show up as a manual action and could drag the whole site.

**Likely.** A page with real state-specific facts is safe and useful. Those facts include codes, licensing, material prices, freight lanes and labor rates. One vendor's 512-page programmatic set had **89%** of location pages indexed, and the pages with unique data and use-case sections did best ([thestacc](https://thestacc.com/blog/programmatic-seo-case-study/)). That is the vendor's own report (grade C).

**Practical structure.** Fan-out queries hit an index, not a URL pattern. A national page with a clearly headed "Houston" or "Florida" section can be retrieved for a Houston sub-query. That is an inference from how retrieval works, not a measured result. So the default is **one strong national page per question, with a regional section only where the facts differ**. Spin off a separate URL only when the regional content is large and unique.

## Competitors left the geo space to cost sites, directories and parasite pages

**Observed (2026-12-02, US search index, not AI answers).** Across nine sample place queries, **no takeoff or estimating software vendor appeared**. Togal AI, STACK, Kreo, Beam AI and Attentive.ai showed only review-site listings. Autodesk ranked for the Texas house-cost query with a national post, not a Texas page. Who wins depends on the query type ([competitor notes, Fixr](https://www.fixr.com/costs/build-house-texas); [BBB](https://bbb.org/us/tx/houston/category/construction-estimate)).

| Query type | Who wins today | Gap for Quotr |
|---|---|---|
| "cost to build a house per sq ft in Texas" | Fixr, HomeAdvisor, Angi, HomeGuide, programmatic cost sites. Ranges conflict: $80–$200 vs $140–$220 ([Fixr](https://www.fixr.com/costs/build-house-texas); [HomeGuide](https://homeguide.com/costs/cost-to-build-a-house-in-texas)) | Homeowner ranges only. Nothing at contractor grade |
| "drywall cost per sq ft Houston" | Angi city pages, Homeyou, Contractor+ city × task pages ([Angi](https://www.angi.com/articles/what-cost-install-drywall/tx/houston); [Contractor+](https://contractorplus.app/resources/construction-costs)) | No labor productivity or material-per-sq-ft view for subs |
| "construction estimating services in Texas" | Clutch, BBB, Procore Network, Fiverr, Craigslist, parasite pages on dev.to and hackmd ([Clutch](https://clutch.co/commercial-development/construction-estimation/texas)) | Winnable only with named local proof. Otherwise it is doorway territory |
| "takeoff services Florida" | Mostly FAA and aviation results ([GitHub Pages](https://floridacost.github.io/construction-takeoff-services-florida)) | Demand is unclear. The query itself is ambiguous |
| "multifamily construction cost per unit Phoenix" | Trade press and broker PDFs. Best figures are 2020–2022 ([AZBEX](https://azbex.com/trends/phoenix-multifamily-pipeline-and-concerns-both-rising)) | No current answer at all |
| "where to buy cabinets wholesale Los Angeles" | BBB, Superpages, Houzz ([BBB](https://bbb.org/us/ca/los-angeles/category/cabinets)) | No factory-direct vs local price or lead-time comparison |
| "importing building materials to Houston port" | Port Houston, TxDOT, Census, forwarders ([Port Houston](https://porthouston.com/wp-content/uploads/2026/04/4-Container-Volume-by-Commodity-2025.pdf)) | No page on duty, HTS codes or landed cost for building materials |

Two lessons follow. First, the software category's absence from place queries is not an open door. It reflects the lack of real place-specific software content. Second, the gaps that are real all sit on **cost, price, port and code questions**. Contractor+ is the closest software analogue, and its 1,845 city × task cost pages state no data source and carry a "2025" heading on a page "Updated December 2, 2026" ([Contractor+](https://contractorplus.app/resources/construction-costs)). A page with a named source, a sample size and a date beats that easily. A page with neither just joins it.

## Quotr can prove California today, and nothing else yet

**Known (internal).** Quotr's provable geography is the Bay Area and Los Angeles. The Bay Area has five procurement projects (Saratoga, Monte Sereno, Hillsborough and two more), the registered office and a homebuilder customer. LA has the FireTips app (Feb 2025) and the rebuild sample estimate ([[Entity fact sheet]]). Published case studies also name customers in **Greenwood, SC** and **Raleigh, NC**. November 2026 prospect calls came from the Chicago area (after Chicago Build) and from abroad. Quotr also exhibited at Dallas Build Expo. That spread matters: a California-only content plan would not match where recent prospects came from. But the evidence is too thin to pick other states. The billing data on 283 trials has **no geography column** ([[ICP trends from billing and GEO]]). No Search Console or GA4 export exists in either repo, so nobody can say where quotr.ai traffic comes from ([[Q-49 Search Console and Bing set-up]]).

**Open gates that block non-California pages.**

| Gate | Status | Why it blocks |
|---|---|---|
| Where Procurement delivers ([[Q-11 Delivery area]], [[CLM-050 Procurement delivery area]]) | The same page says "Final-mile delivery to your CA jobsite" and "delivers to any US port or jobsite, coast to coast" | Every Texas, Florida or Houston procurement page rests on it |
| Can job and price data be published ([[Q-14 Data]]) | Open | The price index, the LA estimate and every cost page need it |
| Service jobs by state and type ([[Q-57 Service job data for original research]]) | Open | The rule is at least 10–20 Texas estimates before a Texas page |
| "Average costs by US zip code" database | Owned or licensed is unknown ([[Entity fact sheet]]) | If licensed, publishing it may breach the license and is commodity content |
| Headquarters city ([[Q-01 Headquarters]]) | San Francisco vs Berkeley | A wrong HQ would copy onto every place page |
| Bay Area project numbers | Totals do not reconcile, and cards show "Client saved ~$0" ([[Optimize vs create]]) | The flagship proof page cannot ship with them |

**Known (internal).** The planning documents already agree. [[Content priorities]] says stop "city-by-city variations". The [[Prompt library]] rule says "Do not build one page per prompt". [[BP-84 construction estimating services california]], the one live place page, is health 60, untested and unread, with the action "make it truly Californian or merge". The tooling disagrees with the plan. The gtm-flywheel config still defines a `location_service` page type ("Construction Estimating Services in {label}") with LocalBusiness schema. The Content OS workbook schedules **26 of 195** articles as "Regional GEO", across Bay Area, LA, California, Florida and Spanish. Those four markets were a consultant hypothesis, not a Quotr request. Left alone, the tooling will produce the doorway pages the plan forbids.

**A warning on the California drafts.** Seven California articles are drafted for Dec 15. The LA fire-rebuild draft states "No Quotr customer or project data". The 2026-12-01 proof run rejected about 30 claims from a steel-home vendor's marketing page and found **0 of 111** claims verified (`Quotr-GEO-AEO/predictive-engine/docs/Proof run 2026-12-01.md`). Public-data-only California pages fail Quotr's own legitimacy test, which needs at least 2 of 3: rules differ, prices differ, Quotr has local data ([[cross_us_geography_index]]). They would compete with Angi and Fixr on Angi's terms.

## Where geography is real: cost, ports, codes and events

The market data shows why place matters for some answers and not others.

**Cost differs a lot by place.** RSMeans city indices run from about 89 (Memphis) to about 129–131 (New York) against a 30-city average of 100 ([RSMeans](https://www.rsmeans.com/media/wysiwyg/quarterly_updates/Q2-2025-Change-Notice.pdf); [Gordian](https://www.gordian.com/resources/city-cost-index/)). Carpenter median wages run from about $26/hour to $38.80 in California (third-party BLS repackaging, unverified) ([WageByState](https://wagebystate.com/carpenter/)). Most of the spread is labor, not material. That helps Quotr: factory-direct finish prices are close to national, while install labor localizes an estimate.

**Ports differ, tariffs do not.** China to LA/Long Beach is about **14–20 days** port to port. China to Houston is about **25–32 days**, and to Savannah or Charleston about **28–38 days** ([Traqo](https://traqocontainer.com/routes); [Customs and Trade Logistics](https://blog.customsandtradelogistics.com/post/typical-transit-time-from-china-to-us-ports-and-door-to-door)). Duties are national. Kitchen cabinets and vanities carry a **25% Section 232 duty that is scheduled to rise to 50% on January 1, 2027** ([Thompson Hine](https://www.thompsonhinesmartrade.com/2026/01/president-trump-delays-section-232-tariff-increase-on-wood-furniture-cabinets-and-vanities/)). So tariff content belongs on one national tracker. "Tariffs in Texas" pages make no sense.

**Codes change the right product in two places.** In Florida's High Velocity Hurricane Zone (Miami-Dade and Broward), windows and exterior doors need a Miami-Dade NOA or Florida Product Approval with TAS 201/202/203 impact testing ([Miami-Dade](https://www.miamidade.gov/building/product-control.asp); [Florida Building Commission](https://www.floridabuilding.org/fbc/commission/FBC_1015/commission_Education_POC/751/751-0-MATERIAL.pdf)). An imported window without one cannot be used there. California's 2025 Title 24 took effect on January 1, 2026, with an emergency wildland-urban interface supplement ([CA BSC](https://www.dgs.ca.gov/bsc/codes)). Cabinets, tile and LVP are likely not caught by either rule (inference; confirm).

**Events concentrate demand.** California issued a record of about **41,800 ADU permits in 2025**, about **26%** of all permitted units in the state ([Backyard ADU](https://backyardadu.net/ca-adu-permits-state-of-the-market/); [HyreADU](https://hyreadu.com/research/california-adu-annual-report/)). The LA fires destroyed nearly **13,000** homes ([CalMatters](https://calmatters.org/housing/2026/01/la-fires-rebuild-permitting/)). By October 2026, about **29%** of Palisades and **42%** of Altadena properties had a permit issued or were further along (secondary source, [The Renology](https://www.therenology.com/journal/palisades-altadena-fire-rebuild-insurance-contractors)). Most finish-material demand is still ahead.

**Volume ranks the later states.** Texas led 2025 permits with **210,217** units, then Florida **178,297**, California **103,856**, North Carolina **86,167**, Georgia **61,196** and Arizona **51,532** (Census data, republished by [Business Stats](https://businesstats.com/us-building-permits-statistics/)). Multifamily rose **29.6%** in Florida and **21.6%** in California ([NAHB](https://www.nahb.org/news-and-economics/housing-economics/state-and-local-data/building-permits-by-state-and-metro-area)). Dallas (66,179) and Houston (65,075) were the largest metros. Volume says where demand is. It does not say where Quotr has proof.

### Geographies, ranked

| Rank | Geography | Why | Quotr proof today | When |
|---|---|---|---|---|
| 1 | Los Angeles (fire rebuild, ADUs) | Event demand, WUI code, about a quarter of California ADU permits; Quotr absent on T47 | Rebuild sample estimate, FireTips | Now, once the sample is anonymized and signed off |
| 2 | Bay Area | All five procurement projects; HQ; BIA Bay Area | Five projects (fix the numbers first) | Now |
| 3 | California statewide | ADU record, Title 24 2025, multifamily +21.6% | Only via 1 and 2 | Sections inside the LA and Bay Area pages first; a state page later |
| 4 | Texas (Dallas, Houston) | Largest permit volume; Houston port; Dallas expo | None found | After Q-11 and at least 10–20 Texas jobs |
| 5 | Florida | HVHZ window rules; multifamily +29.6% | None found | After Q-11, and only if Quotr can supply approved windows |
| 6 | Carolinas | NC #4 in permits; customers in Raleigh and Greenwood | Two case studies | As named case studies, not place pages |
| 7 | Chicago, international | Recent prospects | None | Not before customer and traffic data exist |

## Ranked shortlist: eight candidates, three ship first

The scoring asks four questions per candidate. Does the answer change by place? Does Quotr hold data for that place? Is the AI and search answer weak today? Is the gate open?

| Rank | Candidate | Format | Target prompts | Place changes the answer? | Quotr data | Gate | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Cost to rebuild a house in LA after the fires, line by line ([[R-21 Cost to rebuild a house in Los Angeles after the fires (2026)]]) | One guide with a worked line-item estimate, WUI window notes, permit timing, FireTips link | L-134 / T47 | Yes: code, labor, event | Sample estimate | Anonymize, sign-off, drop the rejected vendor claims | **Ship first** |
| 2 | Bay Area factory-direct vs dealer finish prices ([[R-19 Factory-Direct vs US Dealer Price Index, Q4 2026]]) | Comparison page with project cards, method, sample size, date | E-082 / T14, Bay Area cabinet stems | Yes: dealer price is local | Five projects | Fix "~$0" and totals; Q-14 | **Ship first** |
| 3 | Landed cost and lead time by US gateway ([[R-20 Free landed-cost (DDP) calculator for imported cabinets]]) | One national hub: LA/Long Beach, Oakland, Houston, Savannah, NY/NJ sections; one worked DDP example; links to one tariff tracker | L-118, L-109 / T33, L-114 / T48 | Yes: transit days, drayage | Freight model (TO CONFIRM) | Q-11 for any delivery claim | **Ship first**, with no delivery claim outside CA until Q-11 |
| 4 | Fix or merge BP-84 California services post | Refresh with LA rebuild and California code sections, or 301 to the outsource post | E-075 | Partly | Via 1 | Q-01 (no HQ city until answered) | **Refresh in wave 1** |
| 5 | California ADU and house cost by finish level ([[R-55 California residential build costs 2026]]) | Guide with region and finish-level tables | L-132, L-133 | Yes | None beyond 1 and 2 | Q-57 | Wave 2, only with Quotr numbers |
| 6 | Imported windows in Florida: what NOA and product approval mean for a buyer | Regulatory explainer that links to the national import guide | New FL prompts | Yes: code | None needed for rules | Whether Quotr can supply approved windows | Wave 2. A "what to check" guide only, with no supply claim |
| 7 | Cost per sq ft by trade, with metro sections where counts allow ([[R-40 Residential and Multifamily Construction Cost per Sq Ft by Trade]]) | National data report; a metro section only above a stated job count | L-131, Phoenix-type multifamily stems | Yes | Service jobs (TO CONFIRM) | Q-57, Q-14 | Wave 2–3 |
| 8 | Texas cost-data page (Dallas, Houston) | State page with trades, metros, sample size, BLS wage column | RG Texas stems | Yes | None found | Q-11, at least 10–20 Texas jobs | Wave 3 at the earliest |

**Not on the list, on purpose:** "AI takeoff software for [trade] in [state]", "[trade] estimating services in [city]", "tariffs in [state]", and anything built only from public data or republished RSMeans figures.

This tightens the contract review's 90-day plan, which put California, Texas and Florida state cost pages in Days 1–30 on the condition that the three gates closed by Dec 11 ([[Quotr GEO playbook and contract review]]). As of the 2026-12-01 snapshots, all three gates are still open. Wave 1 should therefore be the three California-backed pages and the BP-84 fix. Texas and Florida move to wave 2 or 3, triggered by data, not by date.

## Do and don't

| Do | Don't |
|---|---|
| Localize a page only when 2 of 3 hold: rules differ, prices differ, Quotr has local data | Build "[software/use case] for [trade] in [state]" pages. The product is identical everywhere |
| Default to one national page with a regional H2 or table row where facts differ | Spin up a URL per state or city because a prompt variant exists |
| Show source, sample size, date range and method on every regional number | Publish a regional figure from a vendor page, a scraped site or an unnamed index |
| Keep tariffs on one national tracker with an "as of" date, linked from place pages | Restate duty rates on each place page |
| Use named, real customer stories for local proof (Raleigh GC, Greenwood SC modular, Bay Area homebuilder) | Imply delivery, offices or service in a state until Q-11 says so |
| Track each engine separately, located and non-located | Assume a win on Perplexity carries to ChatGPT or Google. Their source graphs overlap only about 19–29% ([BrightLocal](https://www.brightlocal.com/research/local-ai-visibility-study/)) |
| Retire or restrict the gtm-flywheel `location_service` page type, and cut the 26 "Regional GEO" workbook rows to the 8 above | Let tooling templates generate place pages the plan forbids |
| Pitch regional data to builder associations and regional business journals | Create a Google Business Profile. Online-only businesses are ineligible ([Google](https://support.google.com/business/answer/13763036)) |

## Known, likely and speculative, side by side

| Claim | Grade | Basis |
|---|---|---|
| ChatGPT uses IP location to rewrite search queries | Known | [OpenAI](https://help.openai.com/en/articles/9237897-chatgpt-search) |
| Google treats region or city pages that funnel to one page as doorways | Known | [Google](https://developers.google.com/search/docs/essentials/spam-policies) |
| Pages built for fan-out variations break the scaled content policy | Known | [Google](https://developers.google.com/search/docs/appearance/ai-features) |
| Quotr was absent on the one place-named test (LA rebuild) | Known | [[2026-09-25 Perplexity S12]] |
| Quotr's only provable geography is California | Known | [[Entity fact sheet]] |
| Engines give the same software brand list in every state | Likely | Consumer national-brand pattern; no B2B test |
| Procurement prompts get localized even without a place in the prompt | Likely | OpenAI rewrite behavior; no B2B test |
| A national page with regional sections gets retrieved for place sub-queries | Likely | How retrieval works; not measured |
| State software pages would raise Quotr's AI mentions | Speculative, and the evidence leans against it | No test exists |
| Texas or Florida is where Quotr's next customers are | Speculative | Permit volume only; no customer or traffic data |
| A Spanish-language pilot would pay off | Speculative | No Quotr data |

## Next experiments, in order

**1. Send the data request this week.** Five items go to Quotr in one message: Q-11 delivery area; Q-14 permission to publish aggregates; Q-57 Service job counts by state and project type for the last 12 months; who owns the zip-code cost database; and trials, paying customers and inbound leads by state, from billing, CRM or signup IP. Ask at the same time for Search Console access with country and region filters (Q-49). Decision rule: no non-California page is briefed until Q-11 has an answer and a state shows at least 10 Service jobs or 5 procurement quotes.

**2. Run a located test on 30 prompts, before the first page ships.** Take the 24 proposed regional prompts in [[regional_geo_seo]] and add 6 trade × state software prompts, such as "AI takeoff software for drywall contractors in Texas" and "best estimating software for electricians in Florida". Run each on ChatGPT, Perplexity (API with user location), Google AI Mode and Gemini. Use four settings: California, Texas, Florida and no location. Do three runs each, and log them as test-run notes. That is 30 × 4 × 4 × 3 = 1,440 answers, so start with Perplexity's API and a manual ChatGPT sample if budget is tight. Decision rules: if at least 80% of software brand names match across locations, close the state-software question for good. If procurement and cost prompts share under 50% of sources across locations, or cite in-state sources most of the time, place pages for those topics are worth the work.

**3. Ship the LA rebuild guide as the single pilot place page.** Baseline T47 and add 5 new LA rebuild prompts before publishing. Re-run at 2 and 6 weeks against 5 untouched national control prompts. The [[Quotr ICP psychology and GEO system]] report flags January 7, 2027 (the fires' second anniversary) as a news peg, which gives a natural earned-media hook.

**4. Test sections against pages.** Publish the landed-cost hub with a Houston section and no Houston URL. Then run "landed cost of cabinets through Houston" prompts with a Texas location. If the hub gets retrieved or cited, the "one page with sections" default holds. If competitors' Houston-specific pages win every time, revisit a separate port page, but only once Quotr has real Houston shipments.

**5. Close the tooling gap.** Disable or restrict the `location_service` page type in `Quotr-GEO-AEO/gtm-flywheel/config/page_types.yaml` to California. Mark the cut "Regional GEO" workbook rows as dropped. Log the decision in the [[Changelog]].

## Conclusion

The real question is not "should Quotr do geography" but "what changes when the place changes". For Quotr's software, nothing does, and Google's policy, the competitor landscape and Quotr's own tests all say to stop there. For Quotr's procurement and cost data, a lot changes: the dealer down the road, the port and its 14 vs 32 days, the window that is illegal in Miami-Dade, the rebuild permit in Altadena. Those answers are thin today, and no software vendor owns them. That is a better opening than any trade × state grid, but it is gated on data Quotr has not yet handed over.

So geography is a data problem before it is a content problem. The fastest way to widen Quotr's map beyond California is not more pages. It is a geography column in billing, a Search Console export and a count of Service jobs by state. With those three in hand, Texas or Florida pages either earn their place with real numbers or are dropped without a single doorway page ever going live.
