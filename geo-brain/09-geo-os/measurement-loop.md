# Measurement Loop: Observe, Diagnose, Intervene, Re-measure

**What this page is for:** How the GEO OS measures AI visibility and turns every lost prompt into the next action. You cannot update anyone's model weights; you can observe an opaque function and optimise against your observations. This page covers what to record, how to diagnose, which intervention to pick, when to refresh, and how to report honestly.

**Last updated:** 2026-11-30

**Sources:** GEO OS notes on measurement and the closed loop; [OpenAI: web search tool](https://developers.openai.com/api/docs/guides/tools-web-search); [Gemini API: grounding with Google Search](https://ai.google.dev/gemini-api/docs/google-search); [Claude API: web search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool); [Perplexity Sonar API](https://docs.perplexity.ai/docs/search/quickstart).

---

## 1. The core idea

Most GEO programmes run *discover → write → publish* and stop. The GEO OS treats publication as the moment a page *enters* measurement:

```text
BASELINE (before writing) → PUBLISH → MEASURE at +14/+30/+60 days → DIAGNOSE each loss
→ ONE smallest intervention → MEASURE AGAIN → record what worked, per engine
```

**Do not build more writing capacity until measurement exists.** Without it you cannot tell a good page from a lucky one. For Quotr this is the binding constraint today: only Perplexity has a baseline, with mostly single runs.

---

## 2. Where to observe

| Method | Use | Caveat |
|---|---|---|
| Consumer apps by hand (ChatGPT, Google AI Mode/AIO, Perplexity, Gemini, Claude, Copilot) | Tier A prompts, accuracy checks on branded prompts | Slow; personalisation must be controlled (see [../04-prompt-library/tracking-set.md](../04-prompt-library/tracking-set.md) §3.4) |
| Search-enabled APIs (OpenAI Responses with web search, Gemini with Google Search grounding, Claude with web search, Perplexity Sonar) | Volume: whole clusters, 3+ runs | **Directional proxies.** They may not match the consumer apps. Say so in every report |
| Tracking tools (Otterly, Peec, Profound, Semrush, Ahrefs) | Automation once the cluster is frozen | Check which surface they actually query |

An engine with no data is reported **"not measured"**, never estimated. Missing data is "no signal", not zero. A model asked to "check ChatGPT" without real access will invent plausible answers; observations must come from real runs.

---

## 3. Selection is not absorption

| Outcome | Question | Typical fix |
|---|---|---|
| **Citation selection** | Did the engine retrieve and cite us at all? | Crawlability, topical match, authority, a page specifically about the question |
| **Citation absorption** | Did our evidence shape the answer text? | Self-contained, evidence-bearing passages; the brand name inside the fact sentence |

A page can sit in a source list while contributing nothing. That looks like success on a dashboard and produces nothing downstream. Quotr's baseline shows both failure types: quotr.ai appeared in the source list of 6 of 32 unbranded answers but was named in 1, and its Service prices were absorbed while being credited to "some firms".

---

## 4. The diagnostic ladder

Find the **weakest stage** and fix only that.

| Observation | Diagnosis | Fix |
|---|---|---|
| Search not triggered | The prompt doesn't induce retrieval | Prompt selection problem, not a content problem |
| Not retrieved | Crawlability, topic match or authority | Technical fix + a more specific asset |
| Retrieved, not cited | Weak evidence, freshness or directness | Direct-answer openings, dates, numbers |
| Cited, not absorbed | Claims not extractable | Rewrite into self-contained evidence-bearing passages |
| Absorbed, not named | Fact detached from the brand | Put "Quotr.ai" in the fact sentence ([style guide](../06-playbooks/geo-writing-style-guide.md) rule 4) |
| Absorbed, no visit | Weak title or description | Rework the entry point |
| Visit, no conversion | Journey or commercial mismatch | CTA and page-level conversion |
| **Incorrect claim about us** | Canonical knowledge and distribution problem | **Fix the source page first** |

The last row has priority. The most common early finding is not absence but an engine confidently stating something wrong, usually traceable to an ambiguous or stale statement on the brand's own site. Quotr's baseline: 5 of 8 branded prompts had an accuracy problem (stale $299.90 "starting price", the unrelated "Quotr Pro" app's ratings, namesakes, a funding conflict).

---

## 5. Stochasticity rules

- **At least 3 runs per prompt per engine** for anything used to judge a page. Compare runs as cohorts.
- Store every run; never only an average.
- Never let one failed test rewrite a page.
- A change is real when it survives repeated runs across engines and months. Citation retention is low (one study: about 10.6% of cited URLs still cited across three waves 14 days apart), so judge on three-month trends.

---

## 6. The citation gap map

Aggregate the baseline by cited domain, then ask the question that turns a scoreboard into a plan: **what job is each cited domain doing for the model?**

Quotr's September 2026 Perplexity baseline (32 unbranded prompts, source lists):

| Domain | Answers it fed | Job it does for the model |
|---|---|---|
| capterra.com | 9 of 32 | Third-party ratings, category lists |
| g2.com | 9 of 32 | Third-party reviews and comparisons |
| reddit.com | 6 of 32 | Practitioner experience and sentiment |
| quotr.ai | 6 of 32 (named in 1) | Read for facts, rarely credited |
| (nobody) | — | Factory-direct landed cost, tariff impact, multifamily/rebuild cost benchmarks ← **opportunity** |

(Brand *mentions* are a separate count: STACK, PlanSwift and Buildxact were each named in 10 of 32, Togal.AI in 8.)

A job that no domain supplies is the opportunity, found by observation rather than keyword guessing. That is the difference between a GEO opportunity map and a content calendar. Quotr's first version of this map: [../03-market/citation-sources-map.md](../03-market/citation-sources-map.md) and [../03-market/white-space.md](../03-market/white-space.md). Rebuild it per engine after each multi-engine round.

---

## 7. Every page carries a hypothesis

Before publishing, write a falsifiable prediction: which cluster, which engines, which metric, which dates (template in [claim-ledger-and-records.md](claim-ledger-and-records.md) §11). Re-run the **same frozen prompts**, never new ones. Report the result even when it is zero.

| | Before | After 30 days | Change |
|---|---|---|---|
| Mentioned | x% | y% | Δ |
| Cited | x% | y% | Δ |
| Relevant quotr.ai URLs cited | n | m | Δ |

**Citation lift attributable to a specific published asset** is the metric that distinguishes a GEO programme from a content service.

---

## 8. Diagnose every loss individually

Aggregates tell you that you lost; diagnosis tells you what to do. Per lost prompt: the winner, *why* it won (answers this exact question? proprietary data? numeric benchmark in the first screen? page specifically about this? title close to the prompt? fresher? third-party corroboration?), our specific deficiency (including position: "our answer is 600 words in"), the failed stage, and **one** intervention. Prompt: [stage-prompts.md](stage-prompts.md) §8.

---

## 9. The intervention menu: smallest action first

| | Action |
|---|---|
| A | Rewrite the answer block |
| B | Add missing evidence |
| C | Add original data |
| D | Add a table |
| E | Add FAQ content |
| F | Improve title / H1 |
| G | Add an internal link |
| H | Build a supporting page |
| I | Update a stale statistic |
| J | Fix technical crawlability |
| K | Consolidate conflicting claims |
| L | Do nothing |

- **One change at a time per page.** Bundled changes can't be attributed, so they teach nothing.
- Prefer A, D, F, G over H. A new page is the most expensive intervention and a last resort.
- **L is real.** Some prompts are lost to a structurally better-resourced source (STACK's review volume, Capterra's category pages). Stop spending on them.
- K is Quotr's highest-value intervention today: conflicting HQ, founding year, funding, factory count and pricing across its own pages.

---

## 10. Version everything and learn per engine

```text
R-12-v1  published            2026-12-01
R-12-v2  + direct-answer table 2026-12-15
R-12-v3  + original dataset    2027-01-05
```

Bind each observation to the page version live at run time. With enough history the programme derives its own rules per engine, for example "original data lifted Gemini citations but not ChatGPT". That evidence is not available any other way and is worth more than any vendor's GEO checklist.

---

## 11. Event-driven refresh, not annual

| Trigger | Meaning |
|---|---|
| `SOURCE_CHANGED` | A cited source published a new edition |
| `COMPETITOR_CHANGED` | A rival published stronger original research |
| `LLM_VISIBILITY_DROP` | Citation share in the cluster fell >20% |
| `SERP_CHANGED` | New pages dominate the source set |
| `CLAIM_STALE` | A claim passed its TTL |
| `SITE_CONTRADICTION` | Quotr's site changed but this page didn't |
| `PROMPT_EMERGES` | A new prompt cluster appeared in observation |

Each trigger creates a refresh task with the evidence attached, so the writer knows what changed. **`SITE_CONTRADICTION` fires first and matters most**: it is exactly the class of error behind the $299.90 problem. Every pricing or plan change on quotr.ai should automatically raise this trigger for every page that mentions price.

---

## 12. The GEO score (the reward function)

Something objective must decide whether a page is good; it must not be the writer's opinion.

```text
GEO_SCORE = 0.30 × citation share
          + 0.20 × brand mention share
          + 0.15 × target prompt coverage
          + 0.15 × citation diversity (distinct quotr.ai URLs cited)
          + 0.10 × competitor displacement
          + 0.10 × organic search performance
```

Weights are a starting hypothesis; tune against outcomes. Report per engine and per sub-cluster, never as one blended number. Quotr's KPI set in [../07-measurement/kpis-and-dashboard.md](../07-measurement/kpis-and-dashboard.md) supplies the inputs.

---

## 13. Reporting frame

| Do not report | Report |
|---|---|
| "AI visibility improved X%" | Which pipeline stage moved, and which did not |
| A single prompt result | Cohort comparisons across repeated runs |
| Citation count alone | Selection and absorption, separately |
| "This tactic works" | "This survived repeated cross-engine testing" |
| One blended engine score | Each engine on its own line |

The honest frame is *where in the funnel we are winning and losing*, not *the lift we caused*. Stakeholders told this in month zero stay through month three; stakeholders promised lift do not.

**Every observation becomes a backlog item tagged with its diagnosed stage**, prioritised alongside new opportunities. A retrieval failure on an existing high-value page usually outranks a new article.

---

## 14. Build order

1. **Prompt universe**: frozen, versioned clusters ([prompt-universe.md](prompt-universe.md)). Cheap; everything depends on it.
2. **Observation store**: structured runs. Manual first.
3. **Experiment store**: observations bound to page versions and hypotheses.
4. **Diagnosis + intervention**: per-prompt loss analysis, smallest action.

Version-level learning (§10) only becomes possible after all four, because it needs history.

---

## Related pages

- [prompt-universe.md](prompt-universe.md): the measurement unit
- [../04-prompt-library/tracking-set.md](../04-prompt-library/tracking-set.md): Quotr's current monthly routine
- [../07-measurement/kpis-and-dashboard.md](../07-measurement/kpis-and-dashboard.md): KPIs and targets
- [../02-current-state/ai-visibility-baseline.md](../02-current-state/ai-visibility-baseline.md): the September 2026 baseline
