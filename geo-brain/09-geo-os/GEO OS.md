---
type: hub
description: "The front door to the GEO OS, the operating method for Quotr's GEO/AEO work."
last_verified: 2026-11-30
---
# GEO OS: Start Here

> [!abstract] What this page is for
> The front door to the GEO OS, the operating method for Quotr's GEO/AEO work. Folders 00–08 say *what* is true about Quotr and the market and *what* to do. The GEO OS says *how* every piece of work is run: how a topic earns a page, how facts are sourced, how a page is checked, how AI visibility is measured, and how losses turn into the next fix.

> [!info]- Sources
> distilled from an internal "Knowledge Company OS" design (August–November 2026), a client-neutral GEO/AEO content system. Only the GEO/AEO method was kept. Tooling, CMS, scripting, publishing-automation and billing material was removed. Google, OpenAI, Anthropic and Perplexity documentation is linked on the pages where it is used.

---

## The idea in one paragraph

The GEO OS is an **evidence-backed content compiler**, not an article writer. An article writer produces prose and hopes it is true. A compiler produces prose where every factual sentence traces to a verified source passage, and it knows which sentences became unsafe when a source changed. Then it measures, engine by engine, whether ChatGPT, Google AI Mode/AI Overviews, Gemini, Perplexity, Claude and Copilot retrieve, cite and actually *use* Quotr, diagnoses each loss, applies the smallest fix and re-measures.

> **Agents and people are disposable workers. The record is the memory.** For any published sentence on quotr.ai we must be able to answer: why does it say this, which source supports it (exact passage), which persona and prompt cluster triggered it, which version is live, and did any engine cite it afterwards?

---

## The loop

```text
DISCOVER → BASELINE AI VISIBILITY → RESEARCH → GAIN GATE → BRIEF → WRITE → VERIFY → HUMAN GATE
   → PUBLISH + LINK → MEASURE → DIAGNOSE EACH LOSS → SMALLEST INTERVENTION → MEASURE AGAIN → LEARN
        ↑                                                                                   │
        └───────────────────────────────────────────────────────────────────────────────────┘
```

Three places send work backwards: the router (choose expand/refresh/merge/nothing instead of create), the information-gain gate (FAIL = do not write), and verification (revise or reject). **A pipeline that only moves forward is a content farm.**

---

## Pages in this folder

| File | What it is |
|---|---|
| [[Principles and gates]] | The 23 non-negotiable rules, the two gates (information gain, verification), risk tiers and human review, and the five things the GEO category gets wrong. |
| [[Article pipeline]] | The 11-stage flow from buyer question to published, linked page: router scoring, fan-out, research, gain gate, brief, writer rules, verification, publish. |
| [[Stage prompts]] | Copy-paste prompts for each stage (router, fan-out, research, gain gate, brief, writer, auditor, diagnoser). Tool-agnostic. |
| [[Claim ledger and records]] | The records every stage produces: persona profile, claim, opportunity, query cluster, evidence pack, briefs, draft, verification report, engine observation, experiment. |
| [[Measurement loop]] | Selection vs absorption, the diagnostic ladder, citation gap map, per-article hypotheses, the intervention menu (A–L), event-driven refresh triggers and the GEO score. |
| [[Prompt universe]] | How to build measurable prompt clusters (40–100 prompts), freeze and version them, and how Quotr's 53-prompt tracking set should grow into clusters. |
| [[Links, crawlers and publish gate]] | Internal-link graph, forward-link debt, sitemap discipline, search vs training crawlers, llms.txt, and the blocking pre-publish checklist. |
| [[Refresh decision rules]] | Data-driven rules for deciding per page: protect, snippet fix, refresh, consolidate, rewrite, tech fix, prune or wait. With thresholds. |
| [[Citability signals]] | 16 passage-level signals (AEO: can a passage be lifted? GEO: is it worth citing?) with the fix for each. A scoring rubric for any page. |
| [[Rollout for Quotr]] | How Quotr runs the OS: pilot scope, the autonomy ladder, what never gets automated, and where the OS changes the existing 30-60-90 plan. |

---

## How the GEO OS plugs into the rest of the brain

| OS concept | Lives in the existing brain at |
|---|---|
| Canonical company truth (the claim registry for Quotr facts) | [[Entity fact sheet]] |
| Persona profiles (ICP objects) | [[Audiences and personas]] |
| Prohibited and risky claims | [[Positioning and proof points]] and the TO CONFIRM list in [[QA log]] |
| Prompt universe (baseline + tracking) | [[Prompt library]], [[Tracking set]] |
| Citation gap map | [[Citation sources map]], [[White space]] |
| Writer texture and Quotr naming rules | [[GEO writing style guide]] |
| Page templates | [[Comparison page template|../06-playbooks/templates/]] |
| Refresh checklist | [[Page refresh checklist]] |
| KPIs and tracking setup | [[KPIs and dashboard]], [[Tracking setup]] |

Where the GEO OS and an older page disagree on *method* (for example, runs per prompt), the GEO OS is the target standard and the older page is the current, lighter routine. Facts about Quotr always come from the fact sheet.

---

## Reading order

1. [[Principles and gates]]: the invariants. Everything else is implementation.
2. [[Measurement loop]]: the weakest part of most GEO programmes, and Quotr's biggest gap (one engine baselined, single runs).
3. [[Article pipeline]], then [[Stage prompts]] when you produce a page.
4. [[Rollout for Quotr]]: what changes this quarter.

---

## The moat, stated once

Not "we write better GEO posts". Anyone can buy that.

**Every published sentence is attributable, refreshable, persona-specific, internally linked and continuously evaluated across search and answer engines.** The defensible asset is not volume; it is knowing precisely which sentences on quotr.ai have become unsafe. Quotr's September 2026 baseline shows why: AI engines repeated Quotr's own stale "$299.90 starting price" from about 13 old URLs. That is a provenance failure, not a content-volume failure.

---

## Related pages

- [[Start here]]: the brain's front door
- [[AI context pack]]: the briefing to paste into AI tools
- [[30-60-90 tasks (export)]]: the plan the OS runs inside
