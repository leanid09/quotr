# How AI answer engines and Google treat location-specific B2B queries, and the evidence on programmatic/location pages (as of December 2026)

Scope note: research done 2026-12-02 with a limited budget (about 15 searches and fetches). Most quantitative evidence is about **consumer local queries** (restaurants, dentists, home services), not B2B construction software or materials procurement. I found **no study of B2B or construction prompts and location**. Every transfer of these findings to Quotr is an inference and is labeled as one. Evidence grades: **A** = primary platform documentation; **B** = large vendor dataset with stated method; **C** = vendor marketing or small/opaque sample; **D** = anecdote or unverified blog.

## 1. Do the engines infer user location and personalize answers or citations? What signals? How often do prompts include a location?

### Takeaway
ChatGPT search documents use of IP-inferred approximate location (country/state/city), optional precise device location (off by default), and saved memories when it rewrites queries for its search providers. Google, OpenAI and Perplexity all localize business answers. For consumer local queries the localization is strong: answers from two different cities share almost no businesses. About 16% of general-audience prompts are explicitly location-based (one survey, grade C). No B2B figure exists.

### Cited Findings
- (A) OpenAI: "ChatGPT may use an approximate location based on your IP address to provide relevant local results." It may estimate country, state or city from IP data. — [OpenAI Help: ChatGPT search](https://help.openai.com/en/articles/9237897-chatgpt-search)
- (A) OpenAI: "Device location sharing is optional and off by default." When on, it is used for nearby businesses, local news and weather. — [OpenAI Help](https://help.openai.com/en/articles/9237897-chatgpt-search)
- (A) OpenAI: "ChatGPT search typically rewrites your query into one or more targeted queries that it sends those providers." IP address and account information are not shared with the providers. If memory is on, "ChatGPT may use relevant saved memories when rewriting a search query." OpenAI's restaurant example rewrites "nearby restaurants" as a San Francisco search. — [OpenAI Help](https://help.openai.com/en/articles/9237897-chatgpt-search)
- (A) OpenAI's own fix for wrong local results: "Include your city, neighborhood, or postal code in your question." A VPN can change the inferred location. — [OpenAI Help](https://help.openai.com/en/articles/9237897-chatgpt-search)
- (A) Perplexity's API has a user-location filter (country, region, city, lat/long). The docs recommend giving city and region for accuracy. This is the developer API, not proof of how the consumer app behaves. — [Perplexity docs: user location filter](https://docs.perplexity.ai/guides/user-location-filter-guide)
- (D) Consumer Perplexity reportedly falls back to IP-based location if no location is set in the profile. Perplexity's AI Profile includes a location field. This comes from a third-party blog and is not confirmed by Perplexity's help center. — [DEV Community](https://dev.to/dr_hernani_costa/perplexity-ai-profile-setup-personalize-your-home-experience-a47); [Perplexity help: profile settings](https://intercom.help/perplexity-ai/en/articles/10352993-profile-settings)
- (A) Google Search shows "From your internet address" when IP was used to estimate general location. — [Google Search Help](https://support.google.com/websearch/answer/179386?hl=en-GB)
- (B/C) Yext (6.8M citations, 1.6M responses, July 1 to August 31, 2025, Gemini/OpenAI/Perplexity via API, run at 200,000+ client locations) states that Google, OpenAI and Perplexity all use the user's location when answering business questions. It did **not** measure explicit-location versus implicit-location prompts. Its 70% rural versus 20% urban first-party figure is a hypothetical, not a result. Yext sells listings management. — [Yext Research](https://www.yext.com/research/article/ai-citations-user-locations-query-context)
- (C) Stacker plus Scrunch (opt-in US consumer panel of "millions" of responses, plus controlled tests of 30 questions from 10 cities in 6 states; ChatGPT data from July 2025, Google AI surfaces from March 2026, both through September 2026):
  - ChatGPT business lists from two cities shared under 2% of business names.
  - 96% of businesses ChatGPT recommended were in the user's state.
  - Google AI Overviews: two runs from the same city shared about half their results; runs from different cities shared 4%.
  - On local queries, about half of local-news citations came from the user's own state, against about 5% by chance.
  - On non-local ChatGPT queries, 13% of citations came from the user's state, against 4.5% by chance.
  - Banking, flu shots and groceries mostly pointed to national brands.
  - No sample sizes per finding and no explanation of the chance baseline. Stacker sells local content distribution.
  - — [Stacker blog](https://stacker.com/blog/ai-citations-have-a-local-bias.-heres-what-that-means-for-distribution)
- (C) Stella Rising (survey of 524 LLM users, January 2026): 16% of prompts are explicitly location-based, 28% mention budget, and about two-thirds of respondents write prompts of 15 words or fewer. The author is Stella Rising's VP of SEO. This is a general audience, not B2B. — [Search Engine Land](https://searchengineland.com/how-real-people-actually-prompt-ai-geo-479731); [Stella Rising infographic](https://www.stellarising.com/blog/infographic-how-people-search-ai)
- (C) G2 survey of 1,000+ B2B software buyers: more than half now start research with an AI chatbot more often than with Google. It does not address location. — [G2 2026 AI search insight report](https://learn.g2.com/g2-2026-ai-search-insight-report?tp=1)

### Inferences
- Location personalization is **documented for ChatGPT** and **observed for Google AI surfaces**, and it is strongest for "find a business near me" intents. Stacker's exception list (banks, groceries) shows that categories served by national brands get national answers. AI takeoff software is a national SaaS category, so it probably behaves like the national-brand categories. This is untested.
- Procurement queries about building materials (supplier, delivery, freight, lead time to a job site) are the Quotr topic most likely to carry or trigger location. Software-selection queries are the least likely.
- ChatGPT rewrites queries using IP-inferred location, so a contractor in Texas who asks "where to buy factory-direct drywall" may get a Texas-targeted sub-query even without typing "Texas". Inferred from OpenAI's restaurant example and not tested for B2B.

### Gaps
- No source on how Gemini app, Claude, Microsoft Copilot or Grok use user location. Not researched within the budget, and I found no official documentation.
- No measured share of B2B or construction prompts that include a location. Quotr's own prompt library and test runs are the best available source.
- Perplexity's consumer-app location behavior is not confirmed by an official help article.

## 2. When a prompt includes a location, what sources get cited?

### Takeaway
For consumer local queries, AI answers cite a mix. Business websites are about 40-50% of citations. Google Business Profile, Yelp and other listings and directories are about a third, and third-party publishers or roundups make up much of the rest. Each engine has its own source graph: ChatGPT leans on Bing and Yelp, Google on Google Business Profile, Perplexity on MapQuest and TripAdvisor. When a query names a place, Google cites a source from that place about 80% of the time (grade C). No study covers B2B or construction-materials queries with a location.

### Cited Findings
- (B) BrightLocal (about 200,000 non-branded local prompts, about 1,300 locations, run on 9-point map grids over 60 days, about 1.9M citations, on ChatGPT, AI Mode and AI Overviews):
  - About 108,000 of about 116,000 unique cited domains (93%) were business websites, but those sites took only 42% of citations.
  - Google Business Profile took about 28.6% of citations and was cited for 94% of businesses.
  - Yelp took about 9.5% and was cited for 85% of businesses.
  - Facebook took about 2.2%, Tripadvisor about 1.8% and Angi under 0.5%.
  - ChatGPT barely uses Google Business Profile.
  - ChatGPT overlaps only about 19-20% with either Google surface on named businesses. AI Mode and AI Overviews share only about 29%.
  - The study reports slightly inconsistent totals (200,085 vs 200,875 prompts). BrightLocal sells local SEO tools.
  - — [BrightLocal Local AI Visibility Study](https://www.brightlocal.com/research/local-ai-visibility-study/)
- (B) Yext (July to August 2025):
  - Gemini: 52.15% of citations come from first-party websites.
  - OpenAI: 48.73% of citations come from listings, mostly Google (465,000+).
  - Perplexity: favors MapQuest for listings (364,000+ citations) and TripAdvisor for reviews (239,000+). Industry-specific directories supply 24% of its citations on unbranded subjective queries, the highest of the three models.
  - Websites supply over 40% of citations for objective unbranded queries.
  - Reddit is about 2% of citations.
  - — [Yext](https://www.yext.com/research/article/ai-citations-user-locations-query-context)
- (C) Stacker plus Scrunch: "When a query names a specific place, Google cites a source from that place 80% of the time." — [Stacker](https://stacker.com/blog/ai-citations-have-a-local-bias.-heres-what-that-means-for-distribution)
- (C) Whitespark (May 2025, 540 queries in Houston, Phoenix and Denver), as summarized in search results:
  - AI Overviews appeared on about 68% of local searches, against 39% for the local pack.
  - AI Overviews appeared on 15% of local-intent queries but 92% of informational local queries.
  - About 60% of AI Overview citations went to third-party publishers (directories, review platforms, news and roundups) and about 40% to individual local businesses.
  - **Conflict:** Search Engine Land attributes the 92%/15% figures to Local Falcon 2025, not Whitespark.
  - — summarized at [Steady Demand research index](https://www.steadydemand.com/local-search-ai-industry-research-index/); [Search Engine Land](https://searchengineland.com/how-real-people-actually-prompt-ai-geo-479731)
- (C) Local Falcon (2025, about 60,000 queries), as summarized in search results:
  - AI Overviews appeared on 40.2% of searches.
  - The rate was 46.1% for local queries without a place name and 35.0% for queries with one.
  - This conflicts sharply with Whitespark's 68%, probably because of different sampling.
  - Not verified against the original.
  - — summarized at [Steady Demand](https://www.steadydemand.com/local-search-ai-industry-research-index/)

### Inferences
- These datasets measure "which business to call" queries. Quotr's location-modified prompts ("factory-direct roofing materials in Florida", "estimating software for electricians in California") are informational and commercial B2B prompts, closer to the informational local queries where AI Overviews appear most often (if the 92% figure holds). Their source mix is unknown.
- Engines draw on different source graphs (Google Business Profile for Google, Bing and Yelp for ChatGPT, MapQuest and TripAdvisor for Perplexity). Coverage on one engine will not carry over to another. Track each engine separately.
- A strong first-party page is necessary but covers only about half the citation opportunity. Listings, directories and third-party roundups make up the rest.

### Gaps
- No study found of state or city cost data in AI answers, such as whether government sources (BLS, Census, state DOT) or cost-data publishers (RSMeans, Homewyse, Fixr) get cited for "[material] cost in [state]" prompts.
- I did not retrieve the original Whitespark, Local Falcon, Ahrefs, Semrush, Seer, Authoritas, SE Ranking, Moz or Profound reports on geo-modified queries. The figures above are secondary summaries.

## 3. Google's current policies (scaled content abuse, doorways, site reputation abuse, AI features guidance)

### Takeaway
Google's spam policies name city and region doorway pages explicitly. Scaled content abuse (announced March 5, 2024) applies "no matter how it's created". Google's AI-features guidance (2026) adds that making separate pages for query fan-out variations, mainly to manipulate rankings or AI responses, violates the scaled content abuse policy. It also says no special schema, llms.txt or "AEO/GEO hacks" are needed. Location pages are allowed only when each page carries distinct value.

### Cited Findings
- (A) **Doorway abuse**, as worded in Google's spam policies:
  - Definition: "Doorway abuse is when sites or pages are created to rank for specific, similar search queries. They lead users to intermediate pages that aren't as useful as the final destination."
  - Examples include "Having multiple domain names or pages targeted at specific regions or cities that funnel users to one page" and "Creating substantially similar pages that are closer to search results than a clearly defined, browseable hierarchy."
  - — [Google Search Central: Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- (A) **Scaled content abuse**, as worded in the same policies:
  - Definition: "when many pages are generated for the primary purpose of manipulating search rankings and not helping users. This abusive practice is typically focused on creating large amounts of unoriginal content that provides little to no value to users, no matter how it's created."
  - Examples include "Using generative AI tools or other similar tools to generate many pages without adding value for users"; scraping or "automated transformations like synonymizing, translating"; and "Stitching or combining content from different web pages without adding value."
  - — [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- (A) Announcement dates: scaled content abuse, site reputation abuse and expired domain abuse were all announced **March 5, 2024**. Site reputation abuse took effect **May 5, 2024**. The post gives no measured reduction figure. (Google's widely quoted "45% less low-quality content" figure was not on this page and is unverified here.) — [Google Search Central blog, March 2024](https://developers.google.com/search/blog/2024/03/core-update-spam-policies)
- (A) **Site reputation policy** covers third-party content published mainly to borrow a host site's ranking signals. The policy page notes changes for the EEA. A linked announcement URL suggests August 2026, but the page shows no date. — [Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- (A) Google's "AI features and your website" guidance (no date shown on the page):
  - Defines query fan-out as "a set of concurrent, related queries generated by the model."
  - Making separate pages for fan-out variations "primarily to manipulate rankings or generative AI responses" violates scaled content abuse.
  - "You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search."
  - "there's no special schema.org markup you need to add." Structured data is still "a good idea" for overall SEO.
  - "optimizing for generative AI search is optimizing for the search experience."
  - Advises against "AEO/GEO hacks" and values "a unique point of view" and first-hand experience.
  - — [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)
- (D) SEO blogs describe 2026 enforcement, including a March 2026 core update "naming" scaled content abuse and a June 24-26, 2026 SpamBrain spam update. Blogs disagree on whether Google's October 2026 AI-guidance change was new policy or documentation only. One says the scaled-content section matches a September 20, 2026 copy. I did not verify these against Google's status dashboard. — [projectrankup](https://projectrankup.com/blog/scaled-content-abuse); [digitaltreed](https://digitaltreed.com/does-google-penalize-ai-content); [skrol.agency](https://www.skrol.agency/blog/google-spam-update)
- (D) Practitioner view: thin city pages are usually just not indexed rather than penalized. A true penalty appears as a manual action in Search Console. Google has published no page-count threshold. — [funsystems.io](https://funsystems.io/blog/are-city-pages-doorway-pages/); [searchmaxxed](https://www.searchmaxxed.com/research/scaled-content-abuse)

### Inferences
- A set like "AI takeoff for [trade] in [50 states]" where only the state name changes fits Google's doorway example ("pages targeted at specific regions or cities that funnel users to one page"). It also fits the new fan-out clause of scaled content abuse. That is the highest-risk pattern.
- The policy wording turns on *purpose* and *value*. Pages with genuinely state-specific facts (codes, licensing, material price indexes, freight lanes, tax, climate-driven spec differences) form a "clearly defined, browseable hierarchy" and are defensible.

### Gaps
- No primary Google statement found with dates for 2025-2026 spam or core updates. Use the Google Search Status Dashboard to confirm them.
- No documented Google penalty on a named B2B or SaaS city-page site from 2024 to 2026 was found.

## 4. When do programmatic location pages still work, and when do they fail?

### Takeaway
The consistent pattern, though the evidence is weak (grades C and D), is that near-duplicate city pages that swap only the name fail, mostly by not being indexed or by being deindexed. Pages with unique data per location and real internal linking survive. I found no rigorous dataset, and no primary evidence on Zillow, Angi, HomeAdvisor, Thumbtack, Homewyse, RSMeans or Fixr cost-by-zip pages in AI answers.

### Cited Findings
- (D) A personal test of 30 programmatic city pages at 99.4% average pairwise similarity (416 of 435 pairs over threshold) got zero pages indexed in six months; they showed as "Discovered, currently not indexed". — [dylan.merigaud.com](https://dylan.merigaud.com/blog/thirty-pages-google-indexed-zero)
- (D) An often-repeated anecdote: a travel site with 50,000 "hotels in [city]" pages, identical except for the city name, saw 98% deindexed within 3 months. The site is not named and no data is shown. — [aureliusmedia](https://www.aureliusmedia.co/blog/is-programmatic-seo-dead)
- (D) Search Engine Journal relays a founder's LinkedIn account of a site deindexed for programmatic SEO. There was no manual action, only deindexing for quality, followed by recovery after fixes. — [Search Engine Journal](https://www.searchenginejournal.com/why-website-deindexed-by-google-for-programmatic-seo-bounced-back/552179/)
- (C) Vendor case study of 512 programmatic pages over 18 months: 89% of location pages were indexed. Pages with unique data, dense internal linking and use-case sections did best. This is the vendor's own report. — [thestacc](https://thestacc.com/blog/programmatic-seo-case-study/)
- (C) Angi appears as a minor citation source (under 0.5%) in BrightLocal's local AI study. — [BrightLocal](https://www.brightlocal.com/research/local-ai-visibility-study/)

### Inferences
- The successful programmatic sites (Zillow-style home values, cost-by-zip calculators) share one trait: each page has data that exists nowhere else on the site. This matches Google's "adding value" test. Their success in AI answers is not measured in the sources found.
- For Quotr, a location page is justified only if Quotr has location-specific proprietary data, such as factory-direct delivered price by state, freight cost or lead time by region, or takeoff benchmarks by region. Never invent such data. Per CLAUDE.md, every number needs a source.

### Gaps
- No primary evidence on how cost-by-location pages (Homewyse, Fixr, RSMeans city cost index, HomeAdvisor or Angi cost guides) perform in ChatGPT, Perplexity or AI Overviews citations.
- No study comparing citation rates of one national page with state sections against many state pages.

## 5. Query fan-out, and the choice between one strong page and many pages

### Takeaway
Google confirms that AI Overviews and AI Mode fan out into concurrent related queries, and that ChatGPT rewrites a prompt into one or more provider queries, using IP location and memory where relevant. No measured study shows whether a national query is expanded into location sub-queries, or the reverse. Google explicitly warns against building pages for fan-out variations. On balance the evidence favors one strong page with regional sections, plus separate pages only where location data really differs.

### Cited Findings
- (A) Google: fan-out is "a set of concurrent, related queries generated by the model." Creating pages for fan-out variations to manipulate AI responses violates scaled content abuse. — [Google AI features](https://developers.google.com/search/docs/appearance/ai-features)
- (A) OpenAI: ChatGPT rewrites a query into "one or more targeted queries" and may use approximate location and memories when doing so. The example localizes "nearby restaurants" to San Francisco. — [OpenAI Help](https://help.openai.com/en/articles/9237897-chatgpt-search)
- (D) Secondary claims about fan-out volume:
  - Ahrefs reportedly found AI Mode runs about 5-11 searches per query.
  - ChatGPT Deep Research can run around 420 searches.
  - Seer Interactive reportedly measured about 10.7 sub-queries per query for Gemini 3.
  - AI Mode exposes no sub-queries, so they must be inferred.
  - None was verified against the original studies.
  - — [airanked.ai](https://airanked.ai/guides/query-fan-out); [LLMRanks](https://llmranks.io/blog/how-google-ai-mode-works-query-fan-out)
- (D) The only "local fan-out" example found is illustrative, not measured: "good dermatologist in [city]" plus a proximity check. The exact number of sub-queries "is not publicly documented". — [Angry Turtle glossary](https://angryturtle.ai/glossary/query-fan-out)

### Inferences
- Fan-out happens against an index. A page can be retrieved for a "[topic] in Texas" sub-query if it has a clearly headed Texas section, so a separate Texas URL is not required. This is an inference from how retrieval works, not a measured fact.
- Practical structure: one authoritative national page per use case. Give it an H2 or H3 per region only where facts differ, and a state-by-state table. Spin off standalone state pages only when the regional content is substantial and unique.

### Gaps
- No measured data on national-to-local or local-to-national sub-query expansion for any engine.
- No data for Claude, Copilot or Grok fan-out behavior.

## 6. Structures and schema that AI extracts well for regional content

### Takeaway
Google says no special schema is needed for AI features, but structured data remains good SEO practice. I found no primary study showing that areaServed, Place or Dataset schema raises AI citation rates. Evidence on structure is mostly inference: clear regional headings and tables that make facts easy to extract.

### Cited Findings
- (A) "there's no special schema.org markup you need to add" for AI features. Structured data is "a good idea to continue using … as part of your overall SEO strategy." — [Google AI features](https://developers.google.com/search/docs/appearance/ai-features)
- (A) Google values "a unique point of view" and first-hand experience over restated information. — [Google AI features](https://developers.google.com/search/docs/appearance/ai-features)
- (C) Unique data and use-case sections were associated with better indexing of location pages. — [thestacc](https://thestacc.com/blog/programmatic-seo-case-study/)

### Inferences
- Use state-by-state tables with a source column and a date, and one regional H2 per real difference. Add areaServed on the Organization or Service markup for factual service coverage, but don't expect it to drive AI citations.
- Listings and directories make up a large share of local citations (section 2). For procurement intents, Quotr's presence on construction-supplier directories and in third-party roundups may matter as much as on-site pages. This is an inference from consumer data.

### Gaps
- No evidence found on Dataset schema or downloadable regional data (CSV) affecting AI citation.
- No test of table versus prose extraction for regional facts in any engine.
