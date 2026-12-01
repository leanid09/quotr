---
type: plan
description: "How Quotr adopts the GEO OS without a big build: the five capabilities to stand up, a 15–20 page pilot, the autonomy ladder for AI-assisted work, what must never be automated, and exactly where the OS changes tasks in the existing [[30-60-90 tasks (export)|30-60-90 plan]]."
last_verified: 2026-11-30
---
# Rollout for Quotr: Running the GEO OS

> [!abstract] What this page is for
> How Quotr adopts the GEO OS without a big build: the five capabilities to stand up, a 15–20 page pilot, the autonomy ladder for AI-assisted work, what must never be automated, and exactly where the OS changes tasks in the existing [[30-60-90 tasks (export)|30-60-90 plan]].

> [!info]- Sources
> GEO OS notes on MVP scope, rollout, the autonomy ladder and guardrails; Quotr's [[30-60-90 tasks (export)]] and [[Entity fact sheet]]. The status of 30-60-90 tasks is not tracked here; check the plan itself.

---

## 1. The short version

**Do not start with a fully autonomous multi-agent content system.** Stand up five capabilities, pilot on 15–20 quotr.ai pages, keep a person on every publish, log every edit, and automate only what has proven reliable on real work. The value of the pilot is not the pages it produces; it is knowing what the system can be trusted to do next.

---

## 2. The five capabilities (anything else is v2)

| # | Capability | What it does | Quotr starting point |
|---|---|---|---|
| 1 | **Source and claim registry** | Claims with exact source passages, versions, review dates, contradictions | The entity fact sheet. Add claim IDs, saved-source links and next-review dates. **Must exist before any new page**, because provenance can't be added later |
| 2 | **Opportunity view** | Search demand + gaps with create/expand/refresh/merge/none recommendations | Search Console + Bing exports, the 282-prompt library, the router score |
| 3 | **Research pack + gain gate** | Evidence packs; the gate that refuses to write | [[Stage prompts]] §3–4 |
| 4 | **Review surface with provenance** | Claims shown inline with their source passages; approvals; inbound-link tasks | A shared doc or sheet per page: section · claim ID · exact quote · source link · reviewer decision |
| 5 | **Engine evaluation + freshness view** | Frozen prompt clusters, selection vs absorption, decay triggers | Extend the tracking-set run log; add the first topic cluster |

Don't build a CMS or custom tooling. Publish into what quotr.ai already uses.

---

## 3. The pilot

- **15–20 pages**, chosen from existing high-value pages (refresh/expand) plus 3–5 new pages in the white space (procurement and landed cost first, where Quotr holds data nobody else publishes).
- **One frozen prompt cluster** for the pilot topic, 40–60 prompts, baselined on at least ChatGPT, Google AI Mode, Perplexity and Gemini with 3 runs each, **before** the first pilot page ships.
- A person approves every publication.
- Every edit logged with its stage of origin (brief, research, writer, auditor).
- Measure **claim accuracy** and **citation behaviour**, not page count.

### Pilot is done when

- [ ] Every published pilot sentence traces to a claim and a saved source
- [ ] Every claim has a next-review date and a last-verified date
- [ ] No orphan pages
- [ ] The pilot cluster has run monthly across four engines with repeated runs
- [ ] At least one refresh fired from a real trigger, regenerated only affected sections, and was re-tested
- [ ] The edit log holds enough data to argue for or against automating one page category

---

## 4. Sequence (phases overlap; only phase 0 is a hard prerequisite)

| Phase | Weeks | Focus |
|---|---|---|
| 0 Foundation | 1–3 | Claim registry from the fact sheet; saved sources; exact-quote rule enforced |
| 1 Intake | 2–4 | Search Console/Bing ingest, site inventory, persona objects, router with all five actions |
| 2 Research | 3–6 | Fan-out, evidence packs, source hierarchy, gain gate |
| 3 Production | 5–8 | Brief, single writer, mechanical checks, independent auditor |
| 4 Publish | 7–10 | Link graph, inbound-link tasks, schema, sitemap discipline, orphan checks |
| 5 Measure | 4–10 | First cluster, four-engine runs, selection/absorption, diagnostic ladder |
| 6 Close the loop | 10–16 | Refresh triggers, claim propagation, versioned diffs, re-test |

Measurement (phase 5) starts early on purpose: the baseline must exist before pilot pages ship.

---

## 5. The autonomy ladder (for AI-assisted work)

Promote stages as they earn it, never the whole pipeline at once.

| Level | AI runs alone | A person still does | Promote when |
|---|---|---|---|
| 0 | Nothing | Everything | — |
| 1 | Router → research → gain gate | Approves the opportunity and gain asset before writing | **Now.** Low risk, most of the time saving |
| 2 | Through verification | Reviews the verified draft | The gain gate has correctly refused several times |
| 3 | Green-tier pages publish after gates | Reviews yellow/red; samples green | Edit log shows no material corrections on green across a real sample |
| 4 | Refresh cycle runs itself | Approves diffs above a change threshold | Claim propagation has run clean repeatedly |

Level 1 is most of the value: stages 1–4 are the expensive, boring work, and stage 4 is where a person would otherwise spend hours writing something that should not exist.

### Guardrails whenever AI runs a stage

- The gain gate is a hard stop, not an instruction. A FAIL ends the run.
- The writer gets no web access, enforced by the tool setup, not by asking nicely.
- Writer and auditor run in separate sessions.
- A stage that stops at a gate alerts a person; nothing fails silently.
- Set a spend ceiling per run and per month before anything runs unattended.

### Never automated

- The first publish of any new page type
- Red-tier content (tariffs and import rules, legal/contract terms, funding and financial claims)
- Anything asserting first-person experience or customer outcomes
- Seeding or changing the claim registry (Quotr facts are entered and confirmed by a person)
- The decision to relax a gate (the one a tired operator is most likely to automate)

---

## 6. What changes in the 30-60-90 plan

The plan's tasks stay. The OS changes *how* some are done and adds four.

| Plan task | GEO OS change |
|---|---|
| A1 Fact sheet sign-off | Becomes the claim registry: add a claim ID, exact source sentence, saved-source link and next-review date to each fact. Price/plan claims get a 30–90-day review cycle |
| A2–A3 Fact-fix sweeps | Treat as claim propagation: for each corrected claim, list every dependent URL (blog posts, llms.txt, schema, directories) and close each one. Re-run the branded prompts afterwards |
| A8 Quotr name inside key facts | This is the "absorbed, not named" fix from the diagnostic ladder. Measure it with `evidence_absorbed` and `brand_cited` separately |
| A9 Sitemaps and lastmod | Add the rule: `lastmod` only on substantive change |
| A11 Cloudflare and AI bots | Check search crawlers specifically; report crawler hits in visibility vs training groups |
| A12 Merge duplicates | Use the CONSOLIDATE rule in [[Refresh decision rules]] |
| A15 Measurement baseline | Upgrade from single runs to **3 runs per prompt per engine** for the pilot cluster; keep the 53-prompt set as the brand-health panel |
| A16 Human fact-check step | Formalise as the verification gate + risk-tier review, with an edit log |
| B3 Second monthly test | Add the per-loss diagnosis and one intervention per lost prompt |
| B5 First original dataset | Run it through the full pipeline as the first pilot page, with a written hypothesis and a baselined cluster |
| B8 Procurement and tariff guides | Red tier for any duty or regulatory claim: a qualified reviewer approves every assertion |

### Added tasks

| ID | Task | Owner | Done when |
|---|---|---|---|
| OS-1 | Convert the fact sheet into claim records (IDs, exact quotes, review dates) | Marketing + GEO consultant | Every High-confidence fact has an ID and a saved source **Started 2026-12-01:** [[Claim registry]] (68 claims, 48 with an exact source sentence, blog dependencies mapped). Remaining: Quotr sign-off and 20 primary sources. |
| OS-2 | Build and freeze `procurement@v1` (40–60 prompts) and baseline it on 4 engines × 3 runs | GEO consultant | Baseline stored per run, not averaged |
| OS-3 | Set up the edit log and review surface for every new or refreshed page | Marketing | First 10 pages logged with stage of origin |
| OS-4 | Turn on the `SITE_CONTRADICTION` trigger: any price, plan or company-fact change on quotr.ai creates a task to check every page that mentions it | Marketing + dev | Next pricing change produces a checked list of affected URLs |

---

## 7. What to resist

- **Scaling before the gain gate holds.** Volume with a weak gate produces exactly the pattern Google's spam policy targets.
- **Automating review because the queue is long.** A long queue is not evidence of reliability.
- **Treating the opportunity score or GEO score as truth.** Both are starting hypotheses; tune against outcomes.
- **Promising causal lift.** Promise pipeline visibility (where Quotr wins and loses, per engine) and deliver it.
- **More writing before more measurement.** Quotr's writing capacity (96 posts in about six months) already outruns its measurement (one engine, single runs).

---

## Related pages

- [[GEO OS]]: GEO OS start page
- [[30-60-90 tasks (export)]]: the task list this page modifies
- [[KPIs and dashboard]]: targets
- [[Principles and gates]]: the rules the pilot enforces
