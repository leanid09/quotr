# GEO OS: Start Here

**What this page is for:** The front door to the GEO OS, the operating method for Quotr's GEO/AEO work. Folders 00–08 say *what* is true about Quotr and the market and *what* to do. The GEO OS says *how* every piece of work is run: how a topic earns a page, how facts are sourced, how a page is checked, how AI visibility is measured, and how losses turn into the next fix.

**Last updated:** 2026-11-30

**Sources:** distilled from an internal "Knowledge Company OS" design (August–November 2026), a client-neutral GEO/AEO content system. Only the GEO/AEO method was kept. Tooling, CMS, scripting, publishing-automation and billing material was removed. Google, OpenAI, Anthropic and Perplexity documentation is linked on the pages where it is used.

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
| [principles-and-gates.md](principles-and-gates.md) | The 23 non-negotiable rules, the two gates (information gain, verification), risk tiers and human review, and the five things the GEO category gets wrong. |
| [article-pipeline.md](article-pipeline.md) | The 11-stage flow from buyer question to published, linked page: router scoring, fan-out, research, gain gate, brief, writer rules, verification, publish. |
| [stage-prompts.md](stage-prompts.md) | Copy-paste prompts for each stage (router, fan-out, research, gain gate, brief, writer, auditor, diagnoser). Tool-agnostic. |
| [claim-ledger-and-records.md](claim-ledger-and-records.md) | The records every stage produces: persona profile, claim, opportunity, query cluster, evidence pack, briefs, draft, verification report, engine observation, experiment. |
| [measurement-loop.md](measurement-loop.md) | Selection vs absorption, the diagnostic ladder, citation gap map, per-article hypotheses, the intervention menu (A–L), event-driven refresh triggers and the GEO score. |
| [prompt-universe.md](prompt-universe.md) | How to build measurable prompt clusters (40–100 prompts), freeze and version them, and how Quotr's 53-prompt tracking set should grow into clusters. |
| [links-crawlers-and-publish-gate.md](links-crawlers-and-publish-gate.md) | Internal-link graph, forward-link debt, sitemap discipline, search vs training crawlers, llms.txt, and the blocking pre-publish checklist. |
| [refresh-decision-rules.md](refresh-decision-rules.md) | Data-driven rules for deciding per page: protect, snippet fix, refresh, consolidate, rewrite, tech fix, prune or wait. With thresholds. |
| [citability-signals.md](citability-signals.md) | 16 passage-level signals (AEO: can a passage be lifted? GEO: is it worth citing?) with the fix for each. A scoring rubric for any page. |
| [rollout-for-quotr.md](rollout-for-quotr.md) | How Quotr runs the OS: pilot scope, the autonomy ladder, what never gets automated, and where the OS changes the existing 30-60-90 plan. |

---

## How the GEO OS plugs into the rest of the brain

| OS concept | Lives in the existing brain at |
|---|---|
| Canonical company truth (the claim registry for Quotr facts) | [../00-quotr/entity-fact-sheet.md](../00-quotr/entity-fact-sheet.md) |
| Persona profiles (ICP objects) | [../00-quotr/audiences-and-personas.md](../00-quotr/audiences-and-personas.md) |
| Prohibited and risky claims | [../00-quotr/positioning-and-proof-points.md](../00-quotr/positioning-and-proof-points.md) and the TO CONFIRM list in [../_meta/qa-log.md](../_meta/qa-log.md) |
| Prompt universe (baseline + tracking) | [../04-prompt-library/prompt-library.md](../04-prompt-library/prompt-library.md), [../04-prompt-library/tracking-set.md](../04-prompt-library/tracking-set.md) |
| Citation gap map | [../03-market/citation-sources-map.md](../03-market/citation-sources-map.md), [../03-market/white-space.md](../03-market/white-space.md) |
| Writer texture and Quotr naming rules | [../06-playbooks/geo-writing-style-guide.md](../06-playbooks/geo-writing-style-guide.md) |
| Page templates | [../06-playbooks/templates/](../06-playbooks/templates/comparison-page.md) |
| Refresh checklist | [../06-playbooks/page-refresh-checklist.md](../06-playbooks/page-refresh-checklist.md) |
| KPIs and tracking setup | [../07-measurement/kpis-and-dashboard.md](../07-measurement/kpis-and-dashboard.md), [../07-measurement/tracking-setup.md](../07-measurement/tracking-setup.md) |

Where the GEO OS and an older page disagree on *method* (for example, runs per prompt), the GEO OS is the target standard and the older page is the current, lighter routine. Facts about Quotr always come from the fact sheet.

---

## Reading order

1. [principles-and-gates.md](principles-and-gates.md): the invariants. Everything else is implementation.
2. [measurement-loop.md](measurement-loop.md): the weakest part of most GEO programmes, and Quotr's biggest gap (one engine baselined, single runs).
3. [article-pipeline.md](article-pipeline.md), then [stage-prompts.md](stage-prompts.md) when you produce a page.
4. [rollout-for-quotr.md](rollout-for-quotr.md): what changes this quarter.

---

## The moat, stated once

Not "we write better GEO posts". Anyone can buy that.

**Every published sentence is attributable, refreshable, persona-specific, internally linked and continuously evaluated across search and answer engines.** The defensible asset is not volume; it is knowing precisely which sentences on quotr.ai have become unsafe. Quotr's September 2026 baseline shows why: AI engines repeated Quotr's own stale "$299.90 starting price" from about 13 old URLs. That is a provenance failure, not a content-volume failure.

---

## Related pages

- [../README.md](../README.md): the brain's front door
- [../ai-context-pack.md](../ai-context-pack.md): the briefing to paste into AI tools
- [../08-action-plan/30-60-90-plan.md](../08-action-plan/30-60-90-plan.md): the plan the OS runs inside
