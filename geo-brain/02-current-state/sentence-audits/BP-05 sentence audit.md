---
type: log
description: 'Sentence-by-sentence fact audit of BP-05 (What Is a Construction Takeoff? (2026 Guide to Accurate Estimating)): 136 units, 6 problems.'
last_verified: 2026-12-01
cssclasses:
- wide
---
# BP-05 sentence audit

> [!abstract] What this page is for
> Every sentence, heading, list item, table row and schema string of [[BP-05 construction takeoff guide|BP-05]] (`construction-takeoff-guide`), checked as a claim. Audit run 2026-12-01 against the [[Claim registry]], saved live pages and web sources. Method: [[Sentence audit 2026-12]].

**Post:** [What Is a Construction Takeoff? (2026 Guide to Accurate Estimating)](https://quotr.ai/blog/construction-takeoff-guide/) · published 2026-04-21 · updated 2026-07-24 · source file `what-is-takeoff-in-construction-from-manual-rulers-to-ai-powered-procurement-1.md`

## Result

- **136 units audited**, 13 of them factual claims (the rest are headings, links, opinion or advice).
- **7 of 13 factual claims verified** (54%): 5 against a source, 2 against the claim registry.
- **6 problems**: 4 medium, 2 low.

| Verdict | Units |
|---|---|
| outdated | 1 |
| misleading | 1 |
| unsupported | 3 |
| blocked | 1 |
| supported | 5 |
| registry-ok | 2 |
| n/a | 123 |

## Problems to fix (most serious first)

| # | Severity | Verdict | Sentence (exact) | What is wrong | Fix |
|---|---|---|---|---|---|
| 019 | medium | outdated | According to the 2025 Workforce Survey by AGC, **92% of construction firms report difficulty filling open positions**, and workforce shortages remain a leading cause of project delays.\ | True for the 2025 survey (https://www.agc.org/news/2025/08/28/construction-workforce-shortages-are-leading-cause-project-delays-immigration-enforcement-affects: "92 percent of contractors report they are having a hard time filling open positions"), but AGC/NCCER released the 2026 survey on Sep 3, 2026 (https://www.agc.org/news/2026/09/03/construction-workforce-shortages-remain-acute-despite-soft-market-conditions-data-centers-strain): "Among firms with craft openings, 88 percent report that those positions are as hard or harder to fill than a year ago"; 42% cite shortages for delays. ENR source is sponsored content. | According to the 2026 AGC and NCCER Workforce Survey, 88% of firms with craft openings say those positions are as hard or harder to fill than a year ago, and worker shortages remain the most commonly cited cause of project delays. (add source: https://www.agc.org/news/2026/09/03/construction-workforce-shortages-remain-acute-despite-soft-market-conditions-data-centers-strain) |
| 043 | medium | unsupported | Industry case studies consistently show improvements in speed, repeatability, and estimator productivity compared to fully manual workflows. | "Industry case studies consistently show..." — no case study named or linked. Searched for independent studies of AI vs manual takeoff productivity; found only vendor marketing (e.g., Oncenter, Trimble blogs), nothing independent showing a consistent result. | Vendors and early adopters report faster, more repeatable takeoffs than fully manual workflows, though results vary by plan quality and trade. |
| 062 | medium | unsupported | Takeoff often consumes the majority of estimating time, making it the highest-leverage point for improving efficiency. | No source. Searched for surveys on the share of estimating time spent on takeoff; only vendor claims (Oncenter white paper "80%") — no independent study showing takeoff is "the majority of estimating time". | Takeoff is one of the most time-consuming steps in estimating, which makes it a high-leverage point for improving efficiency. |
| 136 | medium | blocked | Quotr.ai is an AI-powered construction estimation, takeoff, and procurement platform based in San Francisco.* | [[CLM-044 Headquarters city\|CLM-044]] (to-confirm): HQ city conflicts — /terms says San Francisco, /disambiguation/ says Berkeley. "Do not publish as fact" until Quotr decides (Q-01). | Quotr.ai is an AI-powered construction estimation, takeoff, and procurement platform.* |
| 006 | low | misleading | A **construction takeoff**—also known as a **material takeoff (MTO)** or **quantity takeoff (QTO)**—is the process of measuring and quantifying every material, labor component, and assembly required to complete a construction project. | Calls MTO and QTO aliases of one thing, but the post's own FAQ (S106) says they differ. https://en.wikipedia.org/wiki/Takeoff_(construction) — "There are two variants of the term." Material + labor scope is fine: "Quantity takeoff (QTO) refers to a detailed measurement of materials and labor". | A **construction takeoff** is the process of measuring and quantifying the materials, labor components, and assemblies required to complete a construction project. It comes in two variants: a **material takeoff (MTO)** and a broader **quantity takeoff (QTO)**. |
| 089 | low | unsupported | Some platforms report **potential cost savings in specific material categories**, particularly where traditional supply chains involve multiple distribution layers. | "Some platforms report potential cost savings" — no platform or source named; reads as an indirect nod to Quotr's material-savings % ([[CLM-048 Material savings percentage\|CLM-048]], to-confirm). Not verifiable as written. | Some platforms now pair estimating with sourcing options for specific material categories, particularly where traditional supply chains involve multiple distribution layers. |

## Every unit

`#` is the unit number. `where`: body line number, frontmatter field or schema path. Claims: registry IDs the unit relies on.

| # | Where | Kind | Class | Verdict | Text | Claims | Evidence |
|---|---|---|---|---|---|---|---|
| 001 | title | meta | structural | n/a | What Is a Construction Takeoff? |  |  |
| 002 | title | meta | structural | n/a | (2026 Guide to Accurate Estimating) |  |  |
| 003 | description | meta | opinion-advice | n/a | Learn what a construction takeoff is, how it impacts estimating accuracy, and how AI-assisted workflows help contractors reduce errors and bid faster in 2026. |  | General framing or advice; reasonable, no checkable specifics. |
| 004 | bannerImageAlt | alt-text | structural | n/a | Banner headline asking what a construction takeoff is over a blurred color-coded floor plan with measurement labels. |  |  |
| 005 | postBannerImageAlt | alt-text | structural | n/a | Quotr.ai UI with color-coded residential plan, quantities sidebar, and Add materials panel showing flooring results. |  |  |
| 006 | line 28 | sentence | definition | misleading | A **construction takeoff**—also known as a **material takeoff (MTO)** or **quantity takeoff (QTO)**—is the process of measuring and quantifying every material, labor component, and assembly required to complete a construction project. |  | Calls MTO and QTO aliases of one thing, but the post's own FAQ (S106) says they differ. https://en.wikipedia.org/wiki/Takeoff_(construction) — "There are two variants of the term." Material + labor scope is fine: "Quantity takeoff (QTO) refers to a detailed measurement of materials and labor". |
| 007 | line 30 | sentence | structural | n/a | Before a contractor submits a bid, they must determine: |  |  |
| 008 | line 32 | list-item | opinion-advice | n/a | * Material quantities |  | General framing or advice; reasonable, no checkable specifics. |
| 009 | line 33 | list-item | opinion-advice | n/a | * Labor requirements |  | General framing or advice; reasonable, no checkable specifics. |
| 010 | line 34 | list-item | opinion-advice | n/a | * Project scope |  | General framing or advice; reasonable, no checkable specifics. |
| 011 | line 36 | sentence | opinion-advice | n/a | That process starts with the takeoff. |  | General framing or advice; reasonable, no checkable specifics. |
| 012 | line 38 | sentence | opinion-advice | n/a | Get it right, and your margin holds. |  | General framing or advice; reasonable, no checkable specifics. |
| 013 | line 38 | sentence | opinion-advice | n/a | Get it wrong, and the error compounds across your entire estimate. |  | General framing or advice; reasonable, no checkable specifics. |
| 014 | line 40 | heading | structural | n/a | ## Why Construction Takeoff Accuracy Matters More in 2026 |  |  |
| 015 | line 42 | sentence | opinion-advice | n/a | Construction estimating is becoming increasingly complex due to market volatility and workforce constraints. |  | General framing or advice; reasonable, no checkable specifics. |
| 016 | line 44 | sentence | external-fact | supported | Material prices continue to fluctuate across key categories. |  | https://www.agc.org/news/2026/11/13/construction-input-costs-rise-133-october-2025-october-2026-price-increases-spread-fuel-metals-other — "Metals prices have shot up since tariffs of up to 50% were imposed in 2025." |
| 017 | line 44 | sentence | attributed-quote | supported | According to the Associated General Contractors of America (AGC), construction input costs have seen measurable increases, with materials such as aluminum, steel, and copper experiencing double-digit price changes in recent years. |  | https://www.agc.org/news/2026/11/13/construction-input-costs-rise-133-october-2025-october-2026-price-increases-spread-fuel-metals-other — "Prices jumped year-over-year by 32.9% for steel mill products, 23.3% for aluminum mill shapes and 23.9% for copper and brass mill shapes." (Oct 2026). Note: the post only cites the agc.org homepage; link this release instead. |
| 018 | line 46 | sentence | external-fact | supported | At the same time, labor shortages are putting pressure on project timelines. |  | https://www.agc.org/news/2026/09/03/construction-workforce-shortages-remain-acute-despite-soft-market-conditions-data-centers-strain — "making workforce shortages the most commonly cited cause of project delays." |
| 019 | line 46 | sentence | attributed-quote | outdated | According to the 2025 Workforce Survey by AGC, **92% of construction firms report difficulty filling open positions**, and workforce shortages remain a leading cause of project delays.\ |  | True for the 2025 survey (https://www.agc.org/news/2025/08/28/construction-workforce-shortages-are-leading-cause-project-delays-immigration-enforcement-affects: "92 percent of contractors report they are having a hard time filling open positions"), but AGC/NCCER released the 2026 survey on Sep 3, 2026 (https://www.agc.org/news/2026/09/03/construction-workforce-shortages-remain-acute-despite-soft-market-conditions-data-centers-strain): "Among firms with craft openings, 88 percent report that those positions are as hard or harder to fill than a year ago"; 42% cite shortages for delays. ENR source is sponsored content. |
| 020 | line 49 | sentence | external-fact | supported | Industry analysis also shows that **material costs have increased faster than bid prices**, compressing contractor margins and increasing financial risk in fixed-price contracts.\ |  | https://www.agc.org/index%2ephp/news/2026/07/15/construction-input-costs-remain-sharply-higher-year-ago-despite-june-decline-aluminum-copper-and-0 — "The 7.1 percent annual increase in construction input prices was roughly double the 3.5 percent increase in contractors' bid prices for new nonresidential buildings". Post names no source ("Industry analysis"); cite AGC. |
| 021 | line 52 | sentence | opinion-advice | n/a | In this environment, even small takeoff inaccuracies can lead to significant financial impact. |  | General framing or advice; reasonable, no checkable specifics. |
| 022 | line 52 | sentence | opinion-advice | n/a | For example, a 5% variance on a $2M project represents a $100,000 difference in cost. |  | Illustrative arithmetic; 5% x $2,000,000 = $100,000 is correct. |
| 023 | line 54 | heading | structural | n/a | ## The 4 Types of Construction Takeoff Methods |  |  |
| 024 | line 56 | heading | structural | n/a | ### 1. Manual Takeoff (Paper-Based) |  |  |
| 025 | line 58 | sentence | opinion-advice | n/a | The traditional approach using printed plans and manual measurement tools. |  | General framing or advice; reasonable, no checkable specifics. |
| 026 | line 60 | sentence | structural | n/a | **Limitations:** |  |  |
| 027 | line 62 | list-item | opinion-advice | n/a | * Time-intensive |  | General framing or advice; reasonable, no checkable specifics. |
| 028 | line 63 | list-item | opinion-advice | n/a | * Prone to human error |  | General framing or advice; reasonable, no checkable specifics. |
| 029 | line 64 | list-item | opinion-advice | n/a | * Difficult to standardize |  | General framing or advice; reasonable, no checkable specifics. |
| 030 | line 66 | heading | structural | n/a | ### 2. Digital Takeoff (PDF-Based) |  |  |
| 031 | line 68 | sentence | opinion-advice | n/a | Estimators measure directly on digital drawings using software. |  | General framing or advice; reasonable, no checkable specifics. |
| 032 | line 70 | sentence | structural | n/a | **Limitations:** |  |  |
| 033 | line 72 | list-item | opinion-advice | n/a | * Still manual |  | General framing or advice; reasonable, no checkable specifics. |
| 034 | line 73 | list-item | opinion-advice | n/a | * Dependent on user input |  | General framing or advice; reasonable, no checkable specifics. |
| 035 | line 74 | list-item | opinion-advice | n/a | * Limited automation |  | General framing or advice; reasonable, no checkable specifics. |
| 036 | line 76 | heading | structural | n/a | ### 3. AI-Assisted Takeoff (Modern Workflow) |  |  |
| 037 | line 78 | sentence | opinion-advice | n/a | AI-assisted systems analyze construction drawings using: |  | General framing or advice; reasonable, no checkable specifics. |
| 038 | line 80 | list-item | opinion-advice | n/a | * Computer vision |  | General framing or advice; reasonable, no checkable specifics. |
| 039 | line 81 | list-item | opinion-advice | n/a | * Pattern recognition |  | General framing or advice; reasonable, no checkable specifics. |
| 040 | line 82 | list-item | opinion-advice | n/a | * Automated quantity extraction |  | General framing or advice; reasonable, no checkable specifics. |
| 041 | line 84 | sentence | opinion-advice | n/a | Instead of manually counting, estimators validate and review outputs. |  | General framing or advice; reasonable, no checkable specifics. |
| 042 | line 86 | sentence | opinion-advice | n/a | AI-assisted workflows are designed to **reduce human error and improve consistency**, particularly in large or complex plan sets. |  | General framing or advice; reasonable, no checkable specifics. |
| 043 | line 86 | sentence | external-fact | unsupported | Industry case studies consistently show improvements in speed, repeatability, and estimator productivity compared to fully manual workflows. |  | "Industry case studies consistently show..." — no case study named or linked. Searched for independent studies of AI vs manual takeoff productivity; found only vendor marketing (e.g., Oncenter, Trimble blogs), nothing independent showing a consistent result. |
| 044 | line 88 | sentence | structural | n/a | Explore how this works with [Quotr.ai](https://quotr.ai/) |  |  |
| 045 | line 90 | heading | structural | n/a | ### 4. BIM-Based Takeoff |  |  |
| 046 | line 92 | sentence | opinion-advice | n/a | Extracting quantities directly from 3D models. |  | General framing or advice; reasonable, no checkable specifics. |
| 047 | line 94 | sentence | structural | n/a | **Limitations:** |  |  |
| 048 | line 96 | list-item | opinion-advice | n/a | * Requires BIM adoption |  | General framing or advice; reasonable, no checkable specifics. |
| 049 | line 97 | list-item | opinion-advice | n/a | * Not applicable to all projects |  | General framing or advice; reasonable, no checkable specifics. |
| 050 | line 99 | heading | structural | n/a | ## The Construction Estimating Process |  |  |
| 051 | line 101 | sentence | structural | n/a | A takeoff is one step in a larger estimating workflow: |  |  |
| 052 | line 103 | list-item | structural | n/a | 1. |  |  |
| 053 | line 103 | list-item | opinion-advice | n/a | Scope review |  | General framing or advice; reasonable, no checkable specifics. |
| 054 | line 104 | list-item | structural | n/a | 2. |  |  |
| 055 | line 104 | list-item | opinion-advice | n/a | Quantity takeoff |  | General framing or advice; reasonable, no checkable specifics. |
| 056 | line 105 | list-item | structural | n/a | 3. |  |  |
| 057 | line 105 | list-item | opinion-advice | n/a | Pricing |  | General framing or advice; reasonable, no checkable specifics. |
| 058 | line 106 | list-item | structural | n/a | 4. |  |  |
| 059 | line 106 | list-item | opinion-advice | n/a | Bid assembly |  | General framing or advice; reasonable, no checkable specifics. |
| 060 | line 107 | list-item | structural | n/a | 5. |  |  |
| 061 | line 107 | list-item | opinion-advice | n/a | Submission |  | General framing or advice; reasonable, no checkable specifics. |
| 062 | line 109 | sentence | external-fact | unsupported | Takeoff often consumes the majority of estimating time, making it the highest-leverage point for improving efficiency. |  | No source. Searched for surveys on the share of estimating time spent on takeoff; only vendor claims (Oncenter white paper "80%") — no independent study showing takeoff is "the majority of estimating time". |
| 063 | line 111 | heading | structural | n/a | ## The Gap Between Takeoff and Pricing |  |  |
| 064 | line 113 | sentence | opinion-advice | n/a | In traditional workflows, takeoff and pricing are separate processes. |  | General framing or advice; reasonable, no checkable specifics. |
| 065 | line 115 | sentence | structural | n/a | Estimators: |  |  |
| 066 | line 117 | list-item | opinion-advice | n/a | * Complete quantities |  | General framing or advice; reasonable, no checkable specifics. |
| 067 | line 118 | list-item | opinion-advice | n/a | * Contact suppliers |  | General framing or advice; reasonable, no checkable specifics. |
| 068 | line 119 | list-item | opinion-advice | n/a | * Wait for quotes |  | General framing or advice; reasonable, no checkable specifics. |
| 069 | line 121 | sentence | opinion-advice | n/a | This introduces delays and pricing uncertainty. |  | General framing or advice; reasonable, no checkable specifics. |
| 070 | line 123 | sentence | quotr-fact | registry-ok | Modern platforms like Quotr.ai integrate takeoff with pricing workflows, helping reduce delays and improve decision-making speed. | [[CLM-011 Software capabilities\|CLM-011]] | [[CLM-011 Software capabilities\|CLM-011]] (in-review): Quotr Software does takeoff, estimating, supplier price comparison. /software/: "Line items link to editable markups on the drawing — takeoff and pricing stay tied together." |
| 071 | line 125 | sentence | structural | n/a | Learn more: |  |  |
| 072 | line 127 | list-item | structural | n/a | * [Quotr.ai Software](https://quotr.ai/software) |  |  |
| 073 | line 128 | list-item | structural | n/a | * [Quotr.ai Service](https://quotr.ai/service) |  |  |
| 074 | line 130 | heading | structural | n/a | ## Manual vs AI-Assisted Takeoff |  |  |
| 075 | line 132 | table-row | structural | n/a | \| Metric \| Manual \| AI-Assisted \| |  |  |
| 076 | line 134 | table-row | opinion-advice | n/a | \| Time \| Hours \| Significantly reduced \| |  | General framing or advice; reasonable, no checkable specifics. |
| 077 | line 135 | table-row | opinion-advice | n/a | \| Error risk \| Higher \| Reduced with validation \| |  | General framing or advice; reasonable, no checkable specifics. |
| 078 | line 136 | table-row | opinion-advice | n/a | \| Output consistency \| Variable \| More standardized \| |  | General framing or advice; reasonable, no checkable specifics. |
| 079 | line 138 | sentence | opinion-advice | n/a | AI does not replace estimators—it enhances their ability to make decisions faster and more accurately. |  | General framing or advice; reasonable, no checkable specifics. |
| 080 | line 140 | heading | structural | n/a | ## How AI Construction Takeoff Works |  |  |
| 081 | line 142 | sentence | structural | n/a | When plans are uploaded: |  |  |
| 082 | line 144 | list-item | opinion-advice | n/a | * Object detection identifies components |  | General framing or advice; reasonable, no checkable specifics. |
| 083 | line 145 | list-item | opinion-advice | n/a | * Measurements are calculated automatically |  | General framing or advice; reasonable, no checkable specifics. |
| 084 | line 146 | list-item | opinion-advice | n/a | * Quantities are mapped to materials |  | General framing or advice; reasonable, no checkable specifics. |
| 085 | line 147 | list-item | opinion-advice | n/a | * Confidence scores flag uncertainties |  | General framing or advice; reasonable, no checkable specifics. |
| 086 | line 149 | sentence | opinion-advice | n/a | The estimator validates rather than builds from scratch. |  | General framing or advice; reasonable, no checkable specifics. |
| 087 | line 151 | heading | structural | n/a | ## Beyond Accuracy: Procurement and Cost Efficiency |  |  |
| 088 | line 153 | sentence | opinion-advice | n/a | Modern estimating platforms are increasingly integrating procurement capabilities. |  | General framing or advice; reasonable, no checkable specifics. |
| 089 | line 155 | sentence | external-fact | unsupported | Some platforms report **potential cost savings in specific material categories**, particularly where traditional supply chains involve multiple distribution layers. |  | "Some platforms report potential cost savings" — no platform or source named; reads as an indirect nod to Quotr's material-savings % ([[CLM-048 Material savings percentage\|CLM-048]], to-confirm). Not verifiable as written. |
| 090 | line 157 | sentence | opinion-advice | n/a | These outcomes vary depending on project type, supplier relationships, and sourcing strategy, but reflect a broader shift toward integrated estimating and procurement workflows. |  | General framing or advice; reasonable, no checkable specifics. |
| 091 | line 159 | sentence | structural | n/a | Learn how pricing works:\ |  |  |
| 092 | line 160 | sentence | structural | n/a | [Quotr.ai Pricing ](https://quotr.ai/pricing) |  |  |
| 093 | line 162 | heading | structural | n/a | ## Who Benefits from AI-Assisted Takeoff? |  |  |
| 094 | line 164 | heading | structural | n/a | ### Contractors |  |  |
| 095 | line 166 | list-item | opinion-advice | n/a | * Faster bid turnaround |  | General framing or advice; reasonable, no checkable specifics. |
| 096 | line 167 | list-item | opinion-advice | n/a | * Increased bidding capacity |  | General framing or advice; reasonable, no checkable specifics. |
| 097 | line 168 | list-item | opinion-advice | n/a | * Improved consistency |  | General framing or advice; reasonable, no checkable specifics. |
| 098 | line 170 | sentence | structural | n/a | Explore: [Quotr.ai Software](https://quotr.ai/software) |  |  |
| 099 | line 172 | heading | structural | n/a | ### Developers |  |  |
| 100 | line 174 | list-item | opinion-advice | n/a | * Better cost forecasting |  | General framing or advice; reasonable, no checkable specifics. |
| 101 | line 175 | list-item | opinion-advice | n/a | * Reduced risk exposure |  | General framing or advice; reasonable, no checkable specifics. |
| 102 | line 176 | list-item | opinion-advice | n/a | * Improved planning |  | General framing or advice; reasonable, no checkable specifics. |
| 103 | line 178 | sentence | structural | n/a | Explore: [Quotr.ai Service](https://quotr.ai/service) |  |  |
| 104 | line 182 | heading | structural | n/a | ## Frequently Asked Questions (FAQ) |  |  |
| 105 | line 184 | heading | structural | n/a | ### What is the difference between MTO and QTO? |  |  |
| 106 | line 186 | sentence | definition | supported | A material takeoff (MTO) focuses on materials, while a quantity takeoff (QTO) includes labor and equipment. |  | https://en.wikipedia.org/wiki/Takeoff_(construction) — "Material takeoff identifies, lists and quantifies the raw materials needed for a project, while quantity takeoff is a broader analysis including not just materials but also labor and equipment." (Usage varies; some sources treat them as synonyms — align S006.) |
| 107 | line 188 | heading | structural | n/a | ### How long does a takeoff take? |  |  |
| 108 | line 190 | sentence | opinion-advice | n/a | Manual processes can take several hours, while AI-assisted workflows significantly reduce this time. |  | General framing or advice; reasonable, no checkable specifics. |
| 109 | line 192 | heading | structural | n/a | ### Is AI takeoff reliable? |  |  |
| 110 | line 194 | sentence | opinion-advice | n/a | AI improves consistency, especially when paired with estimator validation. |  | General framing or advice; reasonable, no checkable specifics. |
| 111 | line 196 | heading | structural | n/a | ### Do I need BIM? |  |  |
| 112 | line 198 | sentence | structural | n/a | No. |  |  |
| 113 | line 198 | sentence | quotr-fact | registry-ok | AI takeoff works with standard 2D drawings. | [[CLM-011 Software capabilities\|CLM-011]] | [[CLM-011 Software capabilities\|CLM-011]] (in-review): "Upload a PDF or image plan set and Quotr.ai organizes every sheet." General AI takeoff works on 2D PDFs; BIM not required. |
| 114 | line 200 | sentence | structural | n/a | More resources: |  |  |
| 115 | line 202 | list-item | structural | n/a | * [FAQ ](https://quotr.ai/faq) |  |  |
| 116 | line 203 | list-item | structural | n/a | * [Tutorials](https://quotr.ai/tutorials) |  |  |
| 117 | line 204 | list-item | structural | n/a | * [Blogs](https://quotr.ai/blog/) |  |  |
| 118 | line 208 | heading | structural | n/a | ## Start Faster, Bid Smarter |  |  |
| 119 | line 210 | sentence | opinion-advice | n/a | If your workflow still relies on manual processes, you’re limiting your speed and scalability. |  | General framing or advice; reasonable, no checkable specifics. |
| 120 | line 212 | sentence | structural | n/a | Modern estimating requires: |  |  |
| 121 | line 214 | list-item | opinion-advice | n/a | * Faster turnaround |  | General framing or advice; reasonable, no checkable specifics. |
| 122 | line 215 | list-item | opinion-advice | n/a | * Greater accuracy |  | General framing or advice; reasonable, no checkable specifics. |
| 123 | line 216 | list-item | opinion-advice | n/a | * Integrated pricing |  | General framing or advice; reasonable, no checkable specifics. |
| 124 | line 218 | sentence | structural | n/a | Start here: [Quotr.ai](https://quotr.ai/) |  |  |
| 125 | line 220 | sentence | structural | n/a | Or book a demo: [Click here to book a demo](https://quotr.ai/book-demo) |  |  |
| 126 | line 224 | heading | structural | n/a | ## Sources |  |  |
| 127 | line 226 | list-item | structural | n/a | * Associated General Contractors of America (AGC)\ |  |  |
| 128 | line 227 | sentence | structural | n/a | https://www.agc.org |  |  |
| 129 | line 228 | list-item | structural | n/a | * AGC Workforce Data (2025)\ |  |  |
| 130 | line 229 | sentence | structural | n/a | https://www.agc.org/news/2025/08/28/construction-workforce-shortages-are-leading-cause-project-delays-immigration-enforcement-affects |  |  |
| 131 | line 230 | list-item | structural | n/a | * Engineering News-Record\ |  |  |
| 132 | line 231 | sentence | structural | n/a | https://www.enr.com/articles/62557-report-92-percent-of-construction-firms-struggling-to-hire-workers |  |  |
| 133 | line 232 | list-item | structural | n/a | * ConstructConnect Industry Analysis\ |  |  |
| 134 | line 233 | sentence | structural | n/a | https://www.constructconnect.com/blog/how-contractors-can-beat-high-costs-and-labor-shortages-in-2026 |  |  |
| 135 | line 235 | sentence | structural | n/a | *Published on the Quotr.ai blog. |  |  |
| 136 | line 235 | sentence | quotr-fact | blocked | Quotr.ai is an AI-powered construction estimation, takeoff, and procurement platform based in San Francisco.* | [[CLM-044 Headquarters city\|CLM-044]] | [[CLM-044 Headquarters city\|CLM-044]] (to-confirm): HQ city conflicts — /terms says San Francisco, /disambiguation/ says Berkeley. "Do not publish as fact" until Quotr decides (Q-01). |

## Related

- [[BP-05 construction takeoff guide]] · [[Sentence audit 2026-12]] · [[Claim registry]] · [[Blog claim sweep]]
