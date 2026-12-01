---
type: log
description: 'Sentence-by-sentence fact audit of BP-21 (How Do You Estimate Electrical Work From Drawings? A Step-by-Step Method for Conduit, Devi): 184 units, 12 problems.'
last_verified: 2026-12-01
cssclasses:
- wide
---
# BP-21 sentence audit

> [!abstract] What this page is for
> Every sentence, heading, list item, table row and schema string of [[BP-21 how to estimate electrical work from drawings conduit devices labor|BP-21]] (`how-to-estimate-electrical-work-from-drawings-conduit-devices-labor`), checked as a claim. Audit run 2026-12-01 against the [[Claim registry]], saved live pages and web sources. Method: [[Sentence audit 2026-12]].

**Post:** [How Do You Estimate Electrical Work From Drawings? A Step-by-Step Method for Conduit, Devices, and Labor](https://quotr.ai/blog/how-to-estimate-electrical-work-from-drawings-conduit-devices-labor/) · published 2026-05-20 · source file `how-do-you-estimate-electrical-work-from-drawings-a-step-by-step-method-for-conduit-devices-and-labor.md`

## Result

- **184 units audited**, 32 of them factual claims (the rest are headings, links, opinion or advice).
- **12 of 32 factual claims verified** (38%): 12 against a source, 1 against the claim registry.
- **12 problems**: 4 medium, 8 low.

| Verdict | Units |
|---|---|
| misleading | 3 |
| unsupported | 8 |
| needs-quotr | 1 |
| supported | 12 |
| registry-ok | 1 |
| n/a | 159 |

## Problems to fix (most serious first)

| # | Severity | Verdict | Sentence (exact) | What is wrong | Fix |
|---|---|---|---|---|---|
| 009 | medium | unsupported | Labor alone typically represents 40 to 60 percent of an electrical job's total cost, which means the difference between a profitable bid and a losing one is usually decided at the takeoff table. | No source in the post. Searched: the 40–60% labor share appears only in vendor blogs (Housecall Pro, McCormick Systems), not in a primary survey or NECA/ECM data. | Labor is usually the largest and most variable cost on an electrical job, which means the difference between a profitable bid and a losing one is often decided at the takeoff table. |
| 120 | medium | unsupported | **Profit margin** — typically 10 to 20 percent on electrical work, depending on job type and competitive landscape. | Unsourced percentage. No source in the post; no trade survey found for a 10–20% profit range on electrical work. (Sources list cites vendor blogs only.) | **Profit margin** — set by job type, risk and how competitive the bid is. |
| 127 | medium | unsupported | It is also, on a midsize commercial project, a process that can consume 40 to 60 hours of senior estimator time — most of it spent counting symbols and measuring runs. | Unsourced figure (40–60 hours of senior estimator time on a midsize project). No source found. | It is also, on a midsize commercial project, a process that can take days of senior estimator time — most of it spent counting symbols and measuring runs. |
| 131 | medium | unsupported | In practice, this typically compresses the device-counting and measurement portion of an electrical takeoff from days to under an hour, while raising consistency. | Unsourced speed claim ("days to under an hour"). The only documented Quotr result is [[CLM-018 RL Electric 20 hours to 1-2 hours\|CLM-018]] (in-review): RL Electric (Maricruz): "Takeoffs that used to take us 20 hours can now be completed in just 1–2 hours with Quotr.ai." Speed claims beyond that fall under [[CLM-064 Up to 80% and 90% faster\|CLM-064]] caution. | RL Electric, an electrical contractor using Quotr.ai, says takeoffs that used to take 20 hours now take 1–2 hours, and the counts are more consistent because every symbol is checked the same way. |
| 103 | low | misleading | NECA labor units are stated in man-hours per unit, where the unit may be EA (each), C (per 100), M (per 1,000), or LF (per linear foot). | NECA MLU units are E (each), C (per 100) and M (per 1,000); trade articles (ecmag.com) and Mike Holt forum threads describe conduit as "C" (per 100 ft). LF is not a NECA unit; the MLU also uses "E", not "EA". | NECA labor units are stated in man-hours per unit, where the unit is E (each), C (per 100) or M (per 1,000); conduit is listed per 100 feet. |
| 136 | low | misleading | **Upload the plan set.** PDF, CAD, or scanned plans are ingested and normalized. | Post sells Quotr.ai; CAD import is not a listed Quotr input. https://quotr.ai/software/ (saved 2026-12-01) — "Upload PDF or image plans"; [[CLM-011 Software capabilities\|CLM-011]] (in-review): "PDF and image plans". CAD/export formats are to-confirm ([[CLM-057 Export formats and integrations\|CLM-057]]). | **Upload the plan set.** PDF or image plans, including scans, are ingested and organized sheet by sheet. |
| 183 | low | misleading | - Industry benchmarks on electrical estimating accuracy and labor cost share (Beam AI, MSB Estimating, Universe Estimating, 2025–2026 industry reporting) | Presents vendor blogs (Beam AI is a direct competitor; MSB and Universe Estimating sell estimating services) as "industry benchmarks", with no titles or links. These back the unsupported 40–60% and 1% claims (S008, S009). | delete (or replace with linked primary sources for any statistic kept) |
| 008 | low | unsupported | According to industry benchmarks, even a one percent estimating error on a multimillion-dollar electrical project can produce tens of thousands of dollars in lost margin. | Vague attribution: no benchmark is named or linked. The arithmetic itself holds (1% of a $3M job = $30,000), so the "industry benchmarks" label adds nothing. | On a $3 million electrical contract, a 1 percent estimating error is $30,000 of lost margin. |
| 075 | low | unsupported | Conduit and wire represent the single largest material cost on most electrical projects, which makes accurate measurement non-negotiable. | Unsourced ranking. On many commercial jobs, switchgear, panelboards or lighting fixture packages can outweigh conduit and wire; no source found ranking conduit/wire as the largest material cost "on most projects". | Conduit and wire are among the largest material costs on most electrical projects, which makes accurate measurement non-negotiable. |
| 080 | low | unsupported | The full calculation is: | Introduces the conduit formula (code block, not a separate unit) that adds an unsourced "approx. 5–6 inches per 90° EMT bend" allowance. No NECA/EC&M source found for that figure. The formula also skips the code limit that drives pull boxes: NEC 358.26 (EMT) allows no more than 360° of bends between pull points. | The full calculation is below; treat the bend allowance as your company standard, check it against your own field data, and add a pull box wherever a run exceeds 360° of bends between pull points (NEC 358.26 for EMT). |
| 104 | low | unsupported | The Manual is updated periodically to reflect newer technologies — recent editions added units for electric vehicle supply equipment, cable lashing, pre-cut and field-cut strut, access control, and enclosed magnetic motor starters. | Searched: only a retailer listing for the 2023–2024 edition (4090-23) names these items; NECA's page returned 403. The current edition is 2025–2027 (constructionowners.com). No primary source linked. | add source: NECA edition notes for the 2023–2024 Manual of Labor Units (or delete the item list). |
| 184 | low | needs-quotr | - Quotr.ai internal research and case studies, 2026 | "Quotr.ai internal research" is not named, dated or linked and is not in the registry. | - Quotr.ai, [How RL Electric Cut Estimating Time with AI-Powered Takeoffs](https://quotr.ai/blog/how-rl-electric-cut-estimating-time-with-ai-powered-takeoffs/) |

## Every unit

`#` is the unit number. `where`: body line number, frontmatter field or schema path. Claims: registry IDs the unit relies on.

| # | Where | Kind | Class | Verdict | Text | Claims | Evidence |
|---|---|---|---|---|---|---|---|
| 001 | title | meta | structural | n/a | How Do You Estimate Electrical Work From Drawings? |  |  |
| 002 | title | meta | structural | n/a | A Step-by-Step Method for Conduit, Devices, and Labor |  |  |
| 003 | description | meta | structural | n/a | A field-tested, step-by-step method for estimating electrical work from drawings — covering Division 26 scope review, device counts, conduit takeoffs, NECA labor units, and how AI takeoff compresses the workflow without replacing estimator judgment. |  |  |
| 004 | bannerImageAlt | alt-text | structural | n/a | quotr.ai how-to-estimate-electrical-work-from-drawings-conduit-devices-labor card |  |  |
| 005 | postBannerImageAlt | alt-text | structural | n/a | quotr.ai how-to-estimate-electrical-work-from-drawings-conduit-devices-labor banner |  |  |
| 006 | line 30 | sentence | definition | n/a | Electrical estimating from drawings is the discipline of translating a Division 26 plan set into priced quantities — every conduit run, device, fixture, panel, and labor hour required to install the work. |  |  |
| 007 | line 30 | sentence | opinion-advice | n/a | It is the most error-sensitive task in preconstruction. |  |  |
| 008 | line 30 | sentence | external-fact | unsupported | According to industry benchmarks, even a one percent estimating error on a multimillion-dollar electrical project can produce tens of thousands of dollars in lost margin. |  | Vague attribution: no benchmark is named or linked. The arithmetic itself holds (1% of a $3M job = $30,000), so the "industry benchmarks" label adds nothing. |
| 009 | line 30 | sentence | external-fact | unsupported | Labor alone typically represents 40 to 60 percent of an electrical job's total cost, which means the difference between a profitable bid and a losing one is usually decided at the takeoff table. |  | No source in the post. Searched: the 40–60% labor share appears only in vendor blogs (Housecall Pro, McCormick Systems), not in a primary survey or NECA/ECM data. |
| 010 | line 32 | sentence | opinion-advice | n/a | This guide walks through the exact step-by-step method experienced electrical estimators use to turn a drawing set into a defensible bid — covering scope review, conduit measurement, device counts, NECA labor units, and where AI-powered takeoff is changing the workflow in 2026. |  |  |
| 011 | line 32 | sentence | structural | n/a | For the broader context on how AI is reshaping preconstruction, see our companion guide on [how AI construction takeoff works in 2026](https://quotr.ai/blog/how-ai-construction-takeoff-works-in-2026/). |  |  |
| 012 | line 34 | heading | structural | n/a | ## What Is an Electrical Estimate From Drawings? |  |  |
| 013 | line 36 | sentence | definition | n/a | An electrical estimate from drawings is a structured quantification of every electrical component shown in a project's construction documents, combined with the labor hours required to install them and the indirect costs needed to deliver the job. |  |  |
| 014 | line 36 | sentence | structural | n/a | The estimate is built from three layers: |  |  |
| 015 | line 38 | list-item | structural | n/a | 1. |  |  |
| 016 | line 38 | list-item | definition | n/a | **Quantities** — the count and measurement of every device, fixture, conduit run, wire pull, and panel shown in the electrical drawings. |  |  |
| 017 | line 39 | list-item | structural | n/a | 2. |  |  |
| 018 | line 39 | list-item | definition | n/a | **Costs** — the unit material price for each item, sourced from supplier quotes or live pricing data. |  |  |
| 019 | line 40 | list-item | structural | n/a | 3. |  |  |
| 020 | line 40 | list-item | definition | supported | **Labor** — the man-hours required to install each item, usually derived from the National Electrical Contractors Association (NECA) Manual of Labor Units or an equivalent internal database. |  | https://www.constructionowners.com/news/neca-releases-updated-labor-reference-for-electrical-estimating — "The manual has been used as an estimating resource since 1923." NECA MLU is the standard labor-unit reference; internal databases are a common alternative. |
| 021 | line 42 | sentence | opinion-advice | n/a | Stack overhead, equipment, and target margin on top of those three layers and you have a bid. |  |  |
| 022 | line 42 | sentence | opinion-advice | n/a | Miss any of the three and the bid is wrong before it reaches the GC. |  |  |
| 023 | line 44 | sentence | structural | n/a | For a foundational primer on the takeoff process across all trades, our [construction takeoff guide](https://quotr.ai/blog/construction-takeoff-guide/) covers the underlying mechanics that apply to electrical work as well as plumbing, mechanical, and structural. |  |  |
| 024 | line 46 | heading | structural | n/a | ## Step 1 — Review the Scope and Division 26 Specifications |  |  |
| 025 | line 48 | sentence | opinion-advice | n/a | Before counting a single device, read the specifications. |  |  |
| 026 | line 48 | sentence | definition | supported | Division 26 of the project manual defines what is and is not in the electrical contractor's scope. |  | https://www.wbdg.org/tools/specsintact/Help/SIGeneral/CSIMasterFormat.htm — MasterFormat 2004+ table lists Division 26 "Electrical" (Division 27 "Communications", 28 "Electronic Safety and Security"). |
| 027 | line 48 | sentence | opinion-advice | n/a | The drawings tell you *what* to install; the specs tell you *which version* of it and *under what conditions*. |  |  |
| 028 | line 50 | sentence | opinion-advice | n/a | A complete scope review answers a specific set of questions before takeoff begins: |  |  |
| 029 | line 52 | list-item | opinion-advice | n/a | - Does the scope include temporary power during construction? |  |  |
| 030 | line 53 | list-item | opinion-advice | n/a | - Who is responsible for utility coordination and service entrance work? |  |  |
| 031 | line 54 | list-item | opinion-advice | n/a | - Are light fixtures owner-furnished, owner-furnished/contractor-installed, or contractor-furnished and installed? |  |  |
| 032 | line 55 | list-item | opinion-advice | n/a | - What are the testing, commissioning, and closeout requirements? |  |  |
| 033 | line 56 | list-item | opinion-advice | n/a | - Are there allowances, alternates, or value-engineered items to track separately? |  |  |
| 034 | line 58 | sentence | opinion-advice | n/a | Compare the drawings against the spec sections line by line. |  |  |
| 035 | line 58 | sentence | opinion-advice | n/a | If a panel schedule does not match the load calculations, or a riser diagram contradicts the one-line, issue a Request for Information (RFI) before you finalize the bid. |  |  |
| 036 | line 58 | sentence | opinion-advice | n/a | A clarification before submission costs nothing. |  |  |
| 037 | line 58 | sentence | opinion-advice | n/a | A scope gap discovered during construction costs everything. |  |  |
| 038 | line 60 | sentence | opinion-advice | n/a | This step is where most underbids are born. |  |  |
| 039 | line 60 | sentence | structural | n/a | For a broader look at the failure modes, see our breakdown of [common construction estimating mistakes to avoid](https://quotr.ai/blog/construction-estimating-mistakes-to-avoid/). |  |  |
| 040 | line 62 | heading | structural | n/a | ## Step 2 — Set Up Your Takeoff Template |  |  |
| 041 | line 64 | sentence | opinion-advice | n/a | A disciplined takeoff lives or dies on the structure of the template. |  |  |
| 042 | line 64 | sentence | opinion-advice | n/a | Every electrical estimator's template should contain, at minimum, the following columns: |  |  |
| 043 | line 66 | table-row | structural | n/a | \| Column \| Purpose \| |  |  |
| 044 | line 68 | table-row | definition | n/a | \| Item description \| What is being counted (e.g., "20A duplex receptacle, NEMA 5-20R") \| |  | NEMA 5-20R is the 20 A, 125 V receptacle configuration; example is correct. |
| 045 | line 69 | table-row | structural | n/a | \| Symbol / tag \| The drawing symbol or schedule tag (e.g., "R1") \| |  |  |
| 046 | line 70 | table-row | structural | n/a | \| Location \| Sheet number, floor, room, or system \| |  |  |
| 047 | line 71 | table-row | structural | n/a | \| Quantity \| Numeric count or linear measurement \| |  |  |
| 048 | line 72 | table-row | definition | n/a | \| Unit \| EA, LF, C (per 100), or M (per 1,000) \| |  | EA/LF/C/M are standard takeoff units. |
| 049 | line 73 | table-row | structural | n/a | \| Labor unit \| NECA-based or internal man-hours per unit \| |  |  |
| 050 | line 74 | table-row | structural | n/a | \| Remarks \| Conditions, alternates, RFI flags \| |  |  |
| 051 | line 76 | sentence | opinion-advice | n/a | Break the scope into manageable sections by floor, zone, or system. |  |  |
| 052 | line 76 | sentence | opinion-advice | n/a | On a three-story commercial building, count Floor 1 lighting, then Floor 1 power, then Floor 1 low-voltage, then move to Floor 2. |  |  |
| 053 | line 76 | sentence | opinion-advice | n/a | Jumping between systems on the same sheet is how items get double-counted or missed entirely. |  |  |
| 054 | line 78 | heading | structural | n/a | ## Step 3 — Count Devices, Fixtures, and Equipment Systematically |  |  |
| 055 | line 80 | sentence | opinion-advice | n/a | Counting symbols is the most basic — and most error-prone — step in electrical estimating. |  |  |
| 056 | line 80 | sentence | attributed-quote | supported | The accepted best practice, documented by *EC&M* and used by experienced estimators for decades, is to use colored pencils or pens to mark every symbol as it is counted, and to follow a consistent counting sequence across every project. |  | https://www.ecmweb.com/content/estimating-basics-takeoff (EC&M, Dec. 1, 2000) — "After you've counted a symbol, mark it with a colored pencil or pen to make sure to count it only once." |
| 057 | line 82 | sentence | opinion-advice | n/a | A reliable counting order looks like this: |  |  |
| 058 | line 84 | list-item | structural | n/a | 1. |  |  |
| 059 | line 84 | list-item | opinion-advice | n/a | **Lighting fixtures**, by type designation (A1, B2, etc.) — match each symbol to the fixture schedule legend. |  |  |
| 060 | line 85 | list-item | structural | n/a | 2. |  |  |
| 061 | line 85 | list-item | opinion-advice | n/a | **Switches**, single-pole through four-way, occupancy sensors, dimmers. |  |  |
| 062 | line 86 | list-item | structural | n/a | 3. |  |  |
| 063 | line 86 | list-item | opinion-advice | n/a | **Receptacles**, by NEMA configuration and amperage. |  |  |
| 064 | line 87 | list-item | structural | n/a | 4. |  |  |
| 065 | line 87 | list-item | opinion-advice | n/a | **Special-purpose outlets** — data, telecom, AV, dedicated equipment circuits. |  |  |
| 066 | line 88 | list-item | structural | n/a | 5. |  |  |
| 067 | line 88 | list-item | opinion-advice | n/a | **Panelboards, transformers, disconnects**, and other distribution equipment. |  |  |
| 068 | line 89 | list-item | structural | n/a | 6. |  |  |
| 069 | line 89 | list-item | opinion-advice | n/a | **Fire alarm, security, and low-voltage devices**. |  |  |
| 070 | line 91 | sentence | opinion-advice | n/a | Trace every counted symbol with a consistent color so you can verify your count against the plan visually. |  |  |
| 071 | line 91 | sentence | opinion-advice | n/a | If the project owner forbids markup on the original drawings, work from a 100 percent scale copy or overlay clear film. |  |  |
| 072 | line 93 | sentence | opinion-advice | n/a | **Critical caveat:** symbols that appear in legends, details, or schedules should not be counted as installed quantities. |  |  |
| 073 | line 93 | sentence | opinion-advice | n/a | This is one of the most common sources of double-counting in manual takeoffs and one of the first things experienced reviewers check. |  |  |
| 074 | line 95 | heading | structural | n/a | ## Step 4 — Measure Branch Circuits and Conduit Runs |  |  |
| 075 | line 97 | sentence | external-fact | unsupported | Conduit and wire represent the single largest material cost on most electrical projects, which makes accurate measurement non-negotiable. |  | Unsourced ranking. On many commercial jobs, switchgear, panelboards or lighting fixture packages can outweigh conduit and wire; no source found ranking conduit/wire as the largest material cost "on most projects". |
| 076 | line 99 | sentence | attributed-quote | supported | The standard sequence for measuring branch circuit wiring, as documented by *EC&M*'s long-running estimating guidance, is to take off 2-wire circuits first, then 3-wire circuits, then 4-wire circuits. |  | https://www.ecmweb.com/content/estimating-basics-takeoff (EC&M, Dec. 1, 2000) — "be sure to take off the 2-wire circuits first, the 3-wire circuits next, and then the 4-wire circuits." |
| 077 | line 99 | sentence | opinion-advice | supported | Trace each measured circuit with a distinct color — yellow for 2-wire, blue for 3-wire, and so on. |  | https://www.ecmweb.com/content/estimating-basics-takeoff (EC&M, Dec. 1, 2000) — "It doesn't matter what color you use, just be consistent (i.e. 2-wire - yellow; 3-wire - blue; etc.)." |
| 078 | line 99 | sentence | opinion-advice | n/a | Consistency is what makes the takeoff reviewable later. |  |  |
| 079 | line 101 | sentence | opinion-advice | n/a | For conduit specifically, the run length is not just the straight-line distance between two points. |  |  |
| 080 | line 101 | sentence | external-fact | unsupported | The full calculation is: |  | Introduces the conduit formula (code block, not a separate unit) that adds an unsourced "approx. 5–6 inches per 90° EMT bend" allowance. No NECA/EC&M source found for that figure. The formula also skips the code limit that drives pull boxes: NEC 358.26 (EMT) allows no more than 360° of bends between pull points. |
| 081 | line 111 | sentence | opinion-advice | n/a | Measure horizontally from the drawings using a scaled measuring tape, an architectural rule, or an electronic scale wheel. |  |  |
| 082 | line 111 | sentence | opinion-advice | n/a | Verify the scale on every sheet — title block scales can change between drawings, and an unverified scale can throw a measurement off by 100 percent. |  |  |
| 083 | line 113 | sentence | opinion-advice | n/a | A common rule of thumb: for every 100 feet of conduit, expect to need additional couplings, box connectors, straps, and other fittings. |  |  |
| 084 | line 113 | sentence | opinion-advice | n/a | Build these accessories into your assemblies so they are not forgotten at the bid stage. |  |  |
| 085 | line 115 | heading | structural | n/a | ## Step 5 — Cross-Check Against Schedules and Riser Diagrams |  |  |
| 086 | line 117 | sentence | opinion-advice | n/a | After the takeoff is complete, verify every count against the panel schedule, fixture schedule, device schedule, and one-line diagram. |  |  |
| 087 | line 117 | sentence | opinion-advice | n/a | If your fixture takeoff says 87 Type-A fixtures but the schedule shows 92, something is wrong — and it is almost always the takeoff, not the schedule. |  |  |
| 088 | line 119 | sentence | opinion-advice | n/a | A complete cross-check covers: |  |  |
| 089 | line 121 | list-item | opinion-advice | n/a | - **Panel schedules** — confirm circuit counts and breaker sizes match your branch circuit takeoff. |  |  |
| 090 | line 122 | list-item | opinion-advice | n/a | - **Fixture schedules** — confirm fixture counts by type match your lighting takeoff. |  |  |
| 091 | line 123 | list-item | opinion-advice | n/a | - **Riser diagrams** — confirm feeder sizes, lengths, and equipment locations match your distribution takeoff. |  |  |
| 092 | line 124 | list-item | opinion-advice | n/a | - **Key notes and general notes** — these often contain scope additions that are not shown on the plans (e.g., "provide and install all required fire-stopping at penetrations"). |  |  |
| 093 | line 126 | sentence | opinion-advice | n/a | This is also the stage where you should be looking for inconsistencies that warrant a final RFI — missing details, conflicting information between drawings and specs, or load calculations that do not match the panel schedules. |  |  |
| 094 | line 128 | heading | structural | n/a | ## Step 6 — Apply Labor Units to Build the Labor Estimate |  |  |
| 095 | line 130 | sentence | opinion-advice | n/a | This is where most electrical bids are won or lost. |  |  |
| 096 | line 130 | sentence | definition | n/a | Labor units convert your material quantities into man-hours, and man-hours convert into dollars at your loaded labor rate. |  |  |
| 097 | line 132 | sentence | external-fact | supported | The industry standard reference is the [NECA Manual of Labor Units (MLU)](https://www.necanet.org/education/publications/neca-manual-of-labor-units), which has been the estimating resource of choice for electrical contractors since 1923. |  | https://www.constructionowners.com/news/neca-releases-updated-labor-reference-for-electrical-estimating — "The manual has been used as an estimating resource since 1923." |
| 098 | line 132 | sentence | external-fact | supported | NECA's labor units include normal material handling, drawing study, measurement and layout, material installation, and normal non-productive labor — but explicitly exclude supervision, which must be estimated separately. |  | https://associationdatabase.com/aws/ECAC/pt/sd/news_article/274223/_PARENT/layout_details/false (ECA newsletter, as indexed) — "NECA's labor units include: normal material handling; drawing study, measurement and layout; material installation; and normal non-productive labor"; supervision is not included and is estimated separately. |
| 099 | line 134 | sentence | external-fact | supported | The MLU provides three labor unit columns for every item: |  | https://www.ecmweb.com/construction/estimating/article/20903843/understanding-labor — describes NECA 1, 2 and 3 columns (Normal, Difficult, Very Difficult Installation Conditions). |
| 100 | line 136 | list-item | definition | supported | - **Normal installation conditions** — when site conditions permit maximum productivity. |  | https://www.ecmweb.com/construction/estimating/article/20903843/understanding-labor — Normal: conditions "will permit the maximum productivity of the electricians on a project." |
| 101 | line 137 | list-item | definition | supported | - **Difficult installation conditions** — when one or more factors reduce productivity. |  | https://www.ecmweb.com/construction/estimating/article/20903843/understanding-labor — Difficult: "will permit less than maximum productivity of the electricians on a typical project." |
| 102 | line 138 | list-item | definition | supported | - **Very difficult installation conditions** — when conditions substantially reduce productivity. |  | https://www.ecmweb.com/construction/estimating/article/20903843/understanding-labor — Very Difficult: "will permit substantially less than maximum productivity of the electricians on a typical project." |
| 103 | line 140 | sentence | external-fact | misleading | NECA labor units are stated in man-hours per unit, where the unit may be EA (each), C (per 100), M (per 1,000), or LF (per linear foot). |  | NECA MLU units are E (each), C (per 100) and M (per 1,000); trade articles (ecmag.com) and Mike Holt forum threads describe conduit as "C" (per 100 ft). LF is not a NECA unit; the MLU also uses "E", not "EA". |
| 104 | line 140 | sentence | external-fact | unsupported | The Manual is updated periodically to reflect newer technologies — recent editions added units for electric vehicle supply equipment, cable lashing, pre-cut and field-cut strut, access control, and enclosed magnetic motor starters. |  | Searched: only a retailer listing for the 2023–2024 edition (4090-23) names these items; NECA's page returned 403. The current edition is 2025–2027 (constructionowners.com). No primary source linked. |
| 105 | line 142 | sentence | opinion-advice | n/a | Adjust the base labor units for project-specific conditions: overtime productivity loss, height of work, congestion, phasing, union versus open shop, and project schedule compression. |  |  |
| 106 | line 142 | sentence | opinion-advice | n/a | The judgment of an experienced estimator is what separates a labor estimate that holds in the field from one that produces overruns. |  |  |
| 107 | line 144 | heading | structural | n/a | ## Step 7 — Add Material Costs, Overhead, Equipment, and Margin |  |  |
| 108 | line 146 | sentence | opinion-advice | n/a | The final stack on a complete electrical estimate: |  |  |
| 109 | line 148 | list-item | structural | n/a | 1. |  |  |
| 110 | line 148 | list-item | opinion-advice | n/a | **Direct material cost** — quantities × current unit prices, with a waste factor applied. |  |  |
| 111 | line 149 | list-item | structural | n/a | 2. |  |  |
| 112 | line 149 | list-item | opinion-advice | n/a | **Direct labor cost** — labor hours × loaded labor rate (wages + burden). |  |  |
| 113 | line 150 | list-item | structural | n/a | 3. |  |  |
| 114 | line 150 | list-item | opinion-advice | n/a | **Equipment and tool costs** — lifts, scissor lifts, benders, testing equipment. |  |  |
| 115 | line 151 | list-item | structural | n/a | 4. |  |  |
| 116 | line 151 | list-item | opinion-advice | n/a | **Subcontracted work** — fire alarm certification, testing, specialty trades. |  |  |
| 117 | line 152 | list-item | structural | n/a | 5. |  |  |
| 118 | line 152 | list-item | opinion-advice | n/a | **Indirect costs** — overhead, mobilization, project management. |  |  |
| 119 | line 153 | list-item | structural | n/a | 6. |  |  |
| 120 | line 153 | list-item | external-fact | unsupported | **Profit margin** — typically 10 to 20 percent on electrical work, depending on job type and competitive landscape. |  | Unsourced percentage. No source in the post; no trade survey found for a 10–20% profit range on electrical work. (Sources list cites vendor blogs only.) |
| 121 | line 155 | sentence | external-fact | n/a | Material prices for copper, steel conduit, and LED lighting can move weekly. |  | Reasonable; AGC PPI tables show copper and brass mill shapes +23.9% Oct 2025 → Oct 2026. |
| 122 | line 155 | sentence | opinion-advice | n/a | Build relationships with at least two local suppliers and refresh quotes on every bid. |  |  |
| 123 | line 155 | sentence | opinion-advice | n/a | For fixture packages, send the fixture schedule directly to your lighting rep for a lump-sum quote. |  |  |
| 124 | line 157 | sentence | structural | n/a | For a wider view on how to structure pricing and proposals, see our guide on [how to price a construction job](https://quotr.ai/blog/how-to-price-construction-job/). |  |  |
| 125 | line 159 | heading | structural | n/a | ## How AI Construction Takeoff Changes the Electrical Estimating Workflow |  |  |
| 126 | line 161 | sentence | opinion-advice | n/a | The manual method described above is the proven foundation. |  |  |
| 127 | line 161 | sentence | external-fact | unsupported | It is also, on a midsize commercial project, a process that can consume 40 to 60 hours of senior estimator time — most of it spent counting symbols and measuring runs. |  | Unsourced figure (40–60 hours of senior estimator time on a midsize project). No source found. |
| 128 | line 163 | sentence | opinion-advice | n/a | This is exactly the work that AI-powered takeoff is built to compress. |  |  |
| 129 | line 163 | sentence | external-fact | n/a | Modern AI takeoff platforms detect electrical symbols across an entire plan set automatically — once an estimator identifies a fixture symbol or device tag, the system finds and counts every instance across every sheet in the project. |  | General description; matches Quotr /software/ "Symbol counts across every sheet". |
| 130 | line 163 | sentence | opinion-advice | n/a | Conduit and feeder runs can be measured digitally with linear measurement tools that follow the path of the run on screen rather than requiring a physical scale wheel. |  |  |
| 131 | line 165 | sentence | external-fact | unsupported | In practice, this typically compresses the device-counting and measurement portion of an electrical takeoff from days to under an hour, while raising consistency. |  | Unsourced speed claim ("days to under an hour"). The only documented Quotr result is [[CLM-018 RL Electric 20 hours to 1-2 hours\|CLM-018]] (in-review): RL Electric (Maricruz): "Takeoffs that used to take us 20 hours can now be completed in just 1–2 hours with Quotr.ai." Speed claims beyond that fall under [[CLM-064 Up to 80% and 90% faster\|CLM-064]] caution. |
| 132 | line 165 | sentence | opinion-advice | n/a | The estimator's role shifts from quantity technician to scope reviewer and judgment expert — validating ambiguous detections, interpreting scope notes, and pricing risk. |  |  |
| 133 | line 165 | sentence | quotr-fact | registry-ok | For a documented case study on how this plays out in a real subcontractor's workflow, see [how RL Electric cut estimating time with AI-powered takeoffs](https://quotr.ai/blog/how-rl-electric-cut-estimating-time-with-ai-powered-takeoffs/). | [[CLM-018 RL Electric 20 hours to 1-2 hours\|CLM-018]] | [[CLM-018 RL Electric 20 hours to 1-2 hours\|CLM-018]] (in-review): RL Electric (Maricruz): "Takeoffs that used to take us 20 hours can now be completed in just 1–2 hours with Quotr.ai." Link only; no new metric. |
| 134 | line 167 | sentence | opinion-advice | n/a | A realistic AI takeoff workflow for an electrical estimator looks like this: |  |  |
| 135 | line 169 | list-item | structural | n/a | 1. |  |  |
| 136 | line 169 | list-item | quotr-fact | misleading | **Upload the plan set.** PDF, CAD, or scanned plans are ingested and normalized. | [[CLM-011 Software capabilities\|CLM-011]] | Post sells Quotr.ai; CAD import is not a listed Quotr input. https://quotr.ai/software/ (saved 2026-12-01) — "Upload PDF or image plans"; [[CLM-011 Software capabilities\|CLM-011]] (in-review): "PDF and image plans". CAD/export formats are to-confirm ([[CLM-057 Export formats and integrations\|CLM-057]]). |
| 137 | line 170 | list-item | structural | n/a | 2. |  |  |
| 138 | line 170 | list-item | opinion-advice | n/a | **AI symbol detection.** The system identifies fixtures, devices, and equipment across all sheets. |  |  |
| 139 | line 171 | list-item | structural | n/a | 3. |  |  |
| 140 | line 171 | list-item | opinion-advice | n/a | **Estimator validation.** The estimator reviews detected counts, fixes edge cases, and accepts the takeoff. |  |  |
| 141 | line 172 | list-item | structural | n/a | 4. |  |  |
| 142 | line 172 | list-item | opinion-advice | n/a | **Linear measurement.** Conduit and feeder runs are measured digitally with on-screen tools. |  |  |
| 143 | line 173 | list-item | structural | n/a | 5. |  |  |
| 144 | line 173 | list-item | opinion-advice | n/a | **Labor unit application.** Quantities are mapped to NECA labor units (or the firm's internal database). |  |  |
| 145 | line 174 | list-item | structural | n/a | 6. |  |  |
| 146 | line 174 | list-item | opinion-advice | n/a | **Pricing and proposal.** The takeoff flows into the firm's pricing model and bid platform without re-entry. |  |  |
| 147 | line 176 | sentence | structural | n/a | For estimators wondering how accurate the AI portion of this workflow actually is in practice, our deep dive on [whether AI takeoff is actually accurate yet](https://quotr.ai/blog/is-ai-takeoff-actually-accurate-yet/) covers the benchmarks honestly. |  |  |
| 148 | line 178 | heading | structural | n/a | ## What AI Takeoff Still Cannot Do for Electrical Work |  |  |
| 149 | line 180 | sentence | opinion-advice | n/a | AI takeoff replaces the ruler and the counter. |  |  |
| 150 | line 180 | sentence | opinion-advice | n/a | It does not replace the estimator's judgment. |  |  |
| 151 | line 180 | sentence | opinion-advice | n/a | On electrical work specifically, AI still struggles with: |  |  |
| 152 | line 182 | list-item | opinion-advice | n/a | - **Hand-marked plans and low-quality scans** — symbol detection accuracy degrades on poor-quality source files. |  |  |
| 153 | line 183 | list-item | opinion-advice | n/a | - **Non-standard symbols** — every architect and engineer uses slightly different symbol conventions, and AI models do best on standardized symbol libraries. |  |  |
| 154 | line 184 | list-item | opinion-advice | n/a | - **Scope interpretation** — clauses like "provide allowance for owner-supplied control wiring" require human reading of specs. |  |  |
| 155 | line 185 | list-item | opinion-advice | n/a | - **Constructability judgment** — a senior estimator who has built ten similar projects knows where the drawing will hit reality and the bid will not. |  |  |
| 156 | line 186 | list-item | opinion-advice | n/a | - **Risk pricing** — relationships with suppliers, knowledge of local labor markets, and institutional memory of past projects do not live in software. |  |  |
| 157 | line 188 | sentence | opinion-advice | n/a | The estimators who win in 2026 are not the ones who refuse to adopt AI takeoff. |  |  |
| 158 | line 188 | sentence | opinion-advice | n/a | They are also not the ones who rubber-stamp AI output. |  |  |
| 159 | line 188 | sentence | opinion-advice | n/a | They are the ones who use AI to compress the mechanical work so they can spend more time on the judgment work that actually drives bid quality. |  |  |
| 160 | line 190 | heading | structural | n/a | ## A Defensible Electrical Estimate: The Bottom Line |  |  |
| 161 | line 192 | sentence | opinion-advice | n/a | A good electrical estimate from drawings is built in the same order every time: |  |  |
| 162 | line 194 | list-item | structural | n/a | 1. |  |  |
| 163 | line 194 | list-item | opinion-advice | n/a | Review scope and specs. |  |  |
| 164 | line 195 | list-item | structural | n/a | 2. |  |  |
| 165 | line 195 | list-item | opinion-advice | n/a | Set up a structured takeoff template. |  |  |
| 166 | line 196 | list-item | structural | n/a | 3. |  |  |
| 167 | line 196 | list-item | opinion-advice | n/a | Count devices and fixtures systematically with consistent markup. |  |  |
| 168 | line 197 | list-item | structural | n/a | 4. |  |  |
| 169 | line 197 | list-item | opinion-advice | n/a | Measure conduit and branch circuits, accounting for bends, drops, and waste. |  |  |
| 170 | line 198 | list-item | structural | n/a | 5. |  |  |
| 171 | line 198 | list-item | opinion-advice | n/a | Cross-check counts against schedules and risers. |  |  |
| 172 | line 199 | list-item | structural | n/a | 6. |  |  |
| 173 | line 199 | list-item | opinion-advice | n/a | Apply NECA labor units, adjusted for project conditions. |  |  |
| 174 | line 200 | list-item | structural | n/a | 7. |  |  |
| 175 | line 200 | list-item | opinion-advice | n/a | Stack material, labor, equipment, overhead, and margin. |  |  |
| 176 | line 202 | sentence | opinion-advice | n/a | Skip a step and the bid is exposed. |  |  |
| 177 | line 202 | sentence | opinion-advice | n/a | Follow them in order — with or without AI assistance — and the bid will hold in the field. |  |  |
| 178 | line 204 | sentence | quotr-fact | supported | For electrical contractors who want to compress takeoff time without losing the discipline above, [see Quotr.ai Software](https://quotr.ai/software) and start your first AI-powered electrical takeoff in minutes. |  | https://quotr.ai/software/ (saved 2026-12-01) — "Upload PDF or image plans, detect quantities in minutes, and export a priced bid." |
| 179 | line 208 | heading | structural | n/a | ## Sources |  |  |
| 180 | line 210 | list-item | structural | n/a | - National Electrical Contractors Association — *NECA Manual of Labor Units* |  |  |
| 181 | line 211 | list-item | structural | n/a | - *EC&M Magazine* — "Estimating Basics: The Takeoff" |  | Source exists: https://www.ecmweb.com/content/estimating-basics-takeoff (EC&M, Dec. 1, 2000) |
| 182 | line 212 | list-item | structural | n/a | - Construction Specifications Institute — MasterFormat Division 26 (Electrical) |  |  |
| 183 | line 213 | list-item | structural | misleading | - Industry benchmarks on electrical estimating accuracy and labor cost share (Beam AI, MSB Estimating, Universe Estimating, 2025–2026 industry reporting) |  | Presents vendor blogs (Beam AI is a direct competitor; MSB and Universe Estimating sell estimating services) as "industry benchmarks", with no titles or links. These back the unsupported 40–60% and 1% claims (S008, S009). |
| 184 | line 214 | list-item | quotr-fact | needs-quotr | - Quotr.ai internal research and case studies, 2026 |  | "Quotr.ai internal research" is not named, dated or linked and is not in the registry. |

## Related

- [[BP-21 how to estimate electrical work from drawings conduit devices labor]] · [[Sentence audit 2026-12]] · [[Claim registry]] · [[Blog claim sweep]]
