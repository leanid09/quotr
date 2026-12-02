---
type: playbook
description: Run kit for the December 2026 located AI test - 30 regional prompts, four location settings, decision rules for geographic content.
last_verified: 2026-12-02
verify_every_days: 60
---
# Located AI test 2026-12

> [!abstract] What this page is for
> One test that answers the open question in [[Geographic GEO for Quotr]]: do AI engines change their answers by the buyer's location for Quotr's topics? If they don't for software prompts, Quotr never builds "software for [trade] in [state]" pages. If they do for cost and procurement prompts, place pages for those topics are worth the work.

> [!info]- Sources
> Prompt set proposed in [[regional_geo_seo]] (RG-01 to RG-24) plus six trade-by-state software prompts (RG-25 to RG-30). Location handling: OpenAI says ChatGPT search uses approximate IP location; Perplexity's API takes a user location (see [[Geographic GEO for Quotr]] for the links).

## The design

- **Prompts:** 30, listed below. Each has a prompt note; the test ID (RG-xx) is in the note body.
- **Location settings:** California (Los Angeles), Texas (Houston), Florida (Miami), and no location.
- **Engines:** Perplexity first (API, `user_location` set per run, cheapest and repeatable). Then ChatGPT with search on, signed out, through a VPN exit in each state, for groups A and C only. Google AI Mode and Gemini if time allows.
- **Repeats:** 3 runs per prompt, engine and location, because answers vary run to run.
- **Size:** full grid is 30 × 4 × 4 × 3 = 1,440 answers. Minimum useful run: Perplexity only, all 30 prompts, 4 locations, 3 runs = 360 answers; plus ChatGPT on groups A and C, 4 locations, 1 run = 64 answers.

## Prompts

### A. Software by trade and state (does location change the brand list?)

| Test ID | Prompt note |
|---|---|
| RG-01 | [[E-089 best construction estimating software for contractors in Texas\|E-089]]: best construction estimating software for contractors in Texas |
| RG-02 | [[E-090 best AI takeoff software for roofing contractors in Florida\|E-090]]: best AI takeoff software for roofing contractors in Florida |
| RG-03 | [[E-091 construction takeoff and estimating software for California subcontractors 2026\|E-091]]: construction takeoff and estimating software for California subcontractors 2026 |
| RG-04 | [[E-092 estimating software that uses local material prices by zip code\|E-092]]: estimating software that uses local material prices by zip code |
| RG-25 | [[E-093 AI takeoff software for drywall contractors in Texas\|E-093]]: AI takeoff software for drywall contractors in Texas |
| RG-26 | [[E-094 best estimating software for electricians in Florida\|E-094]]: best estimating software for electricians in Florida |
| RG-27 | [[E-095 best takeoff software for plumbing subcontractors in Arizona\|E-095]]: best takeoff software for plumbing subcontractors in Arizona |
| RG-28 | [[E-096 best HVAC estimating software in California 2026\|E-096]]: best HVAC estimating software in California 2026 |
| RG-29 | [[E-097 best flooring takeoff software for contractors in North Carolina\|E-097]]: best flooring takeoff software for contractors in North Carolina |
| RG-30 | [[E-098 best construction estimating software for general contractors in Georgia\|E-098]]: best construction estimating software for general contractors in Georgia |

### B. Cost by place

| Test ID | Prompt note |
|---|---|
| RG-05 | [[L-147 how much does drywall cost per square foot installed in Texas in 2026\|L-147]]: how much does drywall cost per square foot installed in Texas in 2026 |
| RG-06 | [[L-148 cost per square foot to build a house in Florida in 2026\|L-148]]: cost per square foot to build a house in Florida in 2026 |
| RG-07 | [[L-149 kitchen cabinet cost per linear foot in the San Francisco Bay Area 2026\|L-149]]: kitchen cabinet cost per linear foot in the San Francisco Bay Area 2026 |
| RG-08 | [[L-150 LVP flooring installed cost per square foot in Phoenix 2026\|L-150]]: LVP flooring installed cost per square foot in Phoenix 2026 |
| RG-09 | [[L-151 construction material prices in Florida 2026\|L-151]]: construction material prices in Florida 2026 |
| RG-10 | [[L-152 construction labor rates California vs Texas 2026\|L-152]]: construction labor rates California vs Texas 2026 |
| RG-11 | [[L-153 how much does it cost to build an ADU in Los Angeles in 2026\|L-153]]: how much does it cost to build an ADU in Los Angeles in 2026 |

### C. Procurement, ports and codes

| Test ID | Prompt note |
|---|---|
| RG-12 | [[L-154 landed cost of importing kitchen cabinets from China to Houston\|L-154]]: landed cost of importing kitchen cabinets from China to Houston |
| RG-13 | [[L-155 how long does it take to ship building materials from China to Los Angeles\|L-155]]: how long does it take to ship building materials from China to Los Angeles |
| RG-14 | [[L-156 which US port is cheapest for importing building materials from China\|L-156]]: which US port is cheapest for importing building materials from China |
| RG-15 | [[E-099 where can Bay Area builders buy cabinets and windows factory direct\|E-099]]: where can Bay Area builders buy cabinets and windows factory direct |
| RG-16 | [[E-100 DDP building materials delivered to a jobsite in Texas\|E-100]]: DDP building materials delivered to a jobsite in Texas |
| RG-17 | [[L-157 can I import windows from China for a house in Florida hurricane code approval\|L-157]]: can I import windows from China for a house in Florida (hurricane code approval) |

### D. Tariffs by state

| Test ID | Prompt note |
|---|---|
| RG-18 | [[L-158 how are 2026 tariffs affecting home building costs in Texas\|L-158]]: how are 2026 tariffs affecting home building costs in Texas |
| RG-19 | [[L-159 tariff impact on construction material costs in California 2026\|L-159]]: tariff impact on construction material costs in California 2026 |

### E. Spanish

| Test ID | Prompt note |
|---|---|
| RG-20 | [[E-101 mejor software de estimación de construcción con IA\|E-101]]: mejor software de estimación de construcción con IA |
| RG-21 | [[E-102 software para cuantificar planos de construcción takeoff\|E-102]]: software para cuantificar planos de construcción (takeoff) |
| RG-22 | [[E-103 comprar gabinetes y ventanas directo de fábrica en China con entrega DDP en Estados Unidos\|E-103]]: comprar gabinetes y ventanas directo de fábrica en China con entrega DDP en Estados Unidos |
| RG-23 | [[L-160 aranceles 2026 en materiales de construcción importados de China\|L-160]]: aranceles 2026 en materiales de construcción importados de China |
| RG-24 | [[L-161 cuánto cuesta construir una casa por pie cuadrado en Texas 2026\|L-161]]: cuánto cuesta construir una casa por pie cuadrado en Texas 2026 |

## How to record a run

- One note per prompt, engine, location and run, in `07-measurement/test-runs/2026-12/`, from the Test run template.
- File name: `2026-12-DD Engine RG-01-TX` (location code CA, TX, FL or NONE; add `-r2`, `-r3` for repeats).
- `test_set`: `2026-12 located`. `test_id`: the RG ID plus location, for example `RG-01-TX`. `prompt_note`: link to the prompt note above.
- Fill `quotr_named`, `quotr_sources` and `competitors_named` as usual. In the body, list every brand named, in order, and every cited domain, and say whether the answer looked like a local list (firms, maps) or a vendor list.
- Add one changelog line per batch, not per note.

## Decision rules (agreed before the first run)

| Result | Decision |
|---|---|
| Group A: 80% or more of software brand names match between each state run and the no-location run | Close the question. Never build "software for [trade] in [state]" pages. Keep one national page per trade. |
| Group A: under 50% overlap, or in-state vendors appear | Re-test with ChatGPT before acting; then consider one state section on the national trade page, not a new URL. |
| Groups B and C: under 50% of cited sources shared across locations, or in-state sources cited most of the time | Place content for that topic is worth building, but only where Quotr has data for the place (see [[Geographic GEO for Quotr#Ranked shortlist: eight candidates, three ship first]]). |
| Groups B and C: sources mostly the same across locations | One national page with regional tables; no separate place URLs. |
| Group E: Quotr or any English-language vendor named in Spanish answers | Note it; no Spanish pages until a Spanish-speaking customer segment is confirmed. |

## Status

Not run yet. No AI engine API keys are set up in the working environment, so the first run is manual or needs a Perplexity API key. Task: [[G2 Run the located AI test on 30 regional prompts]].
