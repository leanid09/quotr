# Prompt Universe: The Unit of Measurement

**What this page is for:** How to build prompt clusters that can actually measure whether a page moved AI visibility, and how Quotr's existing 282-prompt library and 53-prompt tracking set should evolve into frozen, versioned clusters.

**Last updated:** 2026-11-30

**Sources:** GEO OS notes on the prompt universe and closed-loop measurement; Quotr's [prompt-library.md](../04-prompt-library/prompt-library.md) and [tracking-set.md](../04-prompt-library/tracking-set.md).

---

## 1. Why a handful of target prompts is not enough

With four target prompts per page, one lucky answer is a 25% swing. You can't separate signal from noise, and you can't tell whether a page won a *topic* or won a *phrasing*. **The unit of measurement is a cluster of 40–100 prompts**, not a page's keyword list.

### Sizing

| Cluster size | Use |
|---|---|
| **< 20** | Not measurable. One lucky answer swings the result |
| **40–60** | Minimum for one page's hypothesis |
| **60–100** | A topic area; supports sub-cluster reporting |
| **150–200+** | A whole programme spanning several topics |

A programme is usually **3–6 clusters**, not one huge list. **Clusters must not overlap**: if two share prompts, lift can't be attributed to either page.

### What this means for Quotr today

The 53-prompt tracking set is a good **brand-health panel** across all topics, but split by topic every slice is under 20 (for example 9 procurement prompts, 6 service prompts). It can show whether Quotr is visible overall; it **cannot** attribute lift to a specific page. Keep it as is, and build topic clusters beside it from the 282-prompt library. Suggested first clusters, matched to where Quotr has evidence and white space:

| Cluster | Seed question (as a buyer says it) | Target size |
|---|---|---|
| `procurement@v1` | "Is it cheaper to buy cabinets and flooring direct from factories in China?" | 60 |
| `outsourced-estimating@v1` | "How much does it cost to outsource a construction estimate?" | 40 |
| `takeoff-software@v1` | "What's the best takeoff software for a small subcontractor?" | 60–80 |
| `brand@v1` | Branded and head-to-head (Quotr vs STACK/Togal/Beam etc.) | 40 |

Build the first cluster for the first pilot page only (see [rollout-for-quotr.md](rollout-for-quotr.md)); don't build all four up front.

---

## 2. The shape: a graph, not a list

One buying question, expanded across how real people phrase it, grouped into sub-clusters:

```text
PROCUREMENT (60)
├─ Is factory-direct cheaper?                 [15]
├─ Tariffs, duties and landed cost            [15]
├─ Quality, lead time and risk                [15]
└─ Decision: who to buy through               [15]
```

Report at cluster and sub-cluster level. "Cited in 31% of the tariff sub-cluster and 4% of the quality sub-cluster" is actionable. "We rank for prompt 3" is not.

---

## 3. Rules

1. **Freeze the wording.** Once baselined, prompt text is immutable. Changing one word destroys comparability with every prior run. New phrasings become new prompt IDs in the next version.
2. **Version the cluster.** `procurement@v1`. Adding prompts creates `@v2`; lift is reported against the version that was baselined.
3. **Three or more runs per prompt per engine.** Store every run; never only an average.
4. **Write prompts the way buyers type them.** Fragments, no punctuation, brand names, budget qualifiers, "should I" constructions. Not keyword phrases.
5. **Include prompts you expect to lose.** A cluster of only winnable prompts can't show competitor displacement and flatters itself.
6. **Include branded prompts.** "Is Quotr legit", "Quotr reviews", "Quotr vs STACK". Brand-defence gaps show up nowhere else. Quotr already has one: an unrelated "Quotr Pro" app's ratings get attached to Quotr.ai, which no keyword tool would surface.

---

## 4. How to build one

1. **Seed** from one buying question, phrased as a buyer would say it out loud.
2. **Expand across the nine branches:** definitions · evaluation criteria · alternatives · implementation · constraints and failure modes · cost · recency · role-specific objections · geography/regulation. Same fan-out as pipeline stage 2, but the output is *measurement*, not a content plan.
3. **Vary phrasing four ways per branch:**
   - Question: "how much does a drywall takeoff cost"
   - Imperative: "recommend takeoff software for a drywall sub"
   - Fragment: "drywall takeoff software price"
   - Situated: "we bid 15 drywall jobs a month and do takeoffs by hand, what should we use"
4. **Add the qualifier ladder:** trade, geography, budget, timing, company size. Qualified prompts have lower volume and much higher intent, and they are where a smaller brand can actually win against STACK or PlanSwift.
5. **Add at least five branded and competitor prompts.**
6. **Tag every prompt:** sub-cluster · funnel stage · persona · trade · expect-to-win (yes/no). The last tag turns the baseline into a prediction that can be scored.

---

## 5. The prompt record

```json
{
  "cluster_id": "procurement@v1",
  "prompt_id": "PR-014",
  "sub_cluster": "landed-cost",
  "text": "how much are tariffs on kitchen cabinets from china for a contractor",
  "funnel_stage": "learn",
  "persona": "DEV",
  "trade": "cabinets",
  "expect_to_win": false,
  "qualifiers": ["origin:china", "buyer:contractor"],
  "added_in_version": "v1"
}
```

Observations join on `prompt_id` ([claim-ledger-and-records.md](claim-ledger-and-records.md) §10).

---

## 6. Cost of running it

Prompts × engines × runs = calls. A 60-prompt cluster × 4 engines × 3 runs = **720 calls per round**. Through APIs that is affordable; by hand it is not, which is why consumer-app checks stay limited to Tier A prompts and branded accuracy checks. Build each baseline once and reuse it; re-run roughly monthly, and stagger clusters across weeks rather than running everything on one day.

---

## 7. The trap

**Never add prompts because a page happens to answer them.** That fits the measurement to the content and manufactures lift that does not exist. The cluster is built from what buyers ask, frozen, and only *then* is content written against the observed gaps. Reverse the order and the system always reports success and never learns.

---

## Related pages

- [measurement-loop.md](measurement-loop.md): how clusters are observed and diagnosed
- [../04-prompt-library/prompt-library.md](../04-prompt-library/prompt-library.md): the 282-prompt source pool
- [../04-prompt-library/tracking-set.md](../04-prompt-library/tracking-set.md): the monthly brand-health panel
- [../04-prompt-library/buyer-questions-by-trade.md](../04-prompt-library/buyer-questions-by-trade.md): real phrasing to seed clusters
