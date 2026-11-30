# Claim Ledger and Records

**What this page is for:** The records every GEO OS stage produces and consumes. Nothing passes between stages as loose prose. Keep these as spreadsheet tabs, Notion databases or JSON files; the format matters less than the fields. The claim record is the core; everything else is scaffolding around it.

**Last updated:** 2026-11-30

**Sources:** GEO OS data model and record schemas (claim, opportunity, query cluster, evidence pack, originality brief, article brief, draft, verification report, observation, prompt, hypothesis).

---

## 1. Persona profile

Do not store a persona as a paragraph in a prompt; the writer then produces generic internet prose. Store an object:

```text
industry · company_size · geography
buyer_role · sophistication_level
jobs_to_be_done[]
pain_points[] · triggering_events[]
objections[] · decision_criteria[]
vocabulary[]               // the words they actually use ("takeoff", "bid day", "landed cost")
funnel_stage
relevant_capabilities[]    // Quotr capabilities that bear on this persona
approved_evidence[]        // customer proof cleared for use
prohibited_claims[]        // true or not, may not be said
```

Every opportunity binds to a specific persona, role, problem and stage. An unbound opportunity is rejected by the router. Quotr's eight personas (SUB, RES, DEV, GC, BUY, SVC, FUND, ALL) live in [../00-quotr/audiences-and-personas.md](../00-quotr/audiences-and-personas.md); convert each into this shape.

---

## 2. Claim (the core record)

```text
claim_id
normalized_claim          // one sentence, canonical form
verbatim                  // EXACT substring of the source — the invariant
source_url · source_title · publisher
published_date · updated_date
retrieved_at
snapshot_ref              // where the saved copy of the source lives
source_type               // primary | standard | expert | industry | ugc
entity · attribute        // e.g. Quotr.ai · Lite plan price
qualifiers · scope        // "per seat per month, US, as of 2026-09"
volatility                // low | medium | high
confidence
contradiction_group       // null, or the group it conflicts within
ttl / next_review         // when it must be re-verified (from volatility)
version
status                    // confirmed | unconfirmed | outdated | conflicting
```

**Rules**

- `verbatim` is an exact substring of the saved source. Checked at write time; a claim that fails never enters the ledger.
- **Claims are never edited in place.** A changed fact creates a new version and triggers propagation to every dependent sentence.
- **Suggested TTLs by volatility** (tune over time): high (prices, plans, funding, tariff rates, competitor features) = 30–90 days; medium (market statistics, review counts) = 3–6 months; low (definitions, standards, how-to steps) = 12 months.
- Only a person who actually checked a source may stamp it as verified. A tool may compute `next_review`, never `last_verified`.

**Quotr mapping.** The entity fact sheet is the claim registry for company facts. Its confidence labels map to `confidence`, its contradiction register maps to `contradiction_group`, and TO CONFIRM maps to `status: unconfirmed`. The Lite price ($79.90) and the retired Solo/Team plans are the textbook case for versioning: the old claim should have been marked `outdated`, and every dependent sentence (about 13 URLs plus llms.txt) found and regenerated.

---

## 3. Content opportunity

```text
opportunity_id · seed_question
persona_id · buyer_role · funnel_stage
demand_evidence           // GSC/Bing queries, sales calls, support tickets, observed prompts
existing_pages[]          // candidates for expand / merge / refresh
score_components          // D, I, B, G, A, F, L, C
score
recommended_action        // create | expand | refresh | merge | none
rejected_alternatives[]   // with reasons
business_value
```

## 4. Query cluster (research)

```text
cluster_id · seed_question
subqueries[]              // by branch: definition, evaluation, alternatives,
                          // implementation, constraints, cost, recency,
                          // objections, jurisdiction
coverage_requirements[]   // must be answered on the page
page_worthy_branches[]    // router decision — usually a small subset
```

Distinct from the **prompt cluster** used for measurement ([prompt-universe.md](prompt-universe.md)): the research cluster decides what the page covers; the prompt cluster decides how we measure it. They start from the same fan-out, but the prompt cluster is frozen.

## 5. Evidence pack

```text
pack_id · cluster_id
claims[]                  // claim_ids
source_snapshots[]        // immutable
coverage_map              // subquery → supporting claims
gaps[]                    // subqueries with no acceptable source
contradictions[]
```

`gaps` matter as much as `claims`: each gap is either a research failure or a genuine information-gain opportunity, and the gate must know which.

## 6. Originality brief (gate output)

```text
brief_id · pack_id
existing_leaders[]        // the top results today
gain_asset_type           // dataset | workflow | interview | comparison | tool |
                          // counterexample | new-data | synthesis | failure-conditions
gain_asset_description
gain_verdict              // PASS | FAIL
fail_reason · unblock_evidence
```

## 7. Article brief

```text
brief_id · persona_id · slug
primary_question · intent
coverage_requirements[]
approved_claim_ids[]
gain_asset · section_plan[]
required_internal_destinations[]
voice_profile · prohibited_claims[]
conversion_path
risk_tier                 // green | yellow | red
```

## 8. Article draft (section-level, never a blob)

```text
draft_id · brief_id · version
sections[]
  heading · purpose · direct_answer
  supporting_claim_ids[] · caveats · example
  internal_link_placeholders[] · conversion_relevance
faq[] · charts[] · internal_links[] (live | forward)
displacement_sentence · unsupported_requests[]
metadata                  // title, description, schema, canonical
```

## 9. Verification report

```text
report_id · draft_id
mechanical_checks[]       // check, pass/fail, detail
auditor_findings[]        // section, severity, finding, suggested action
unsupported_sentences[] · claim_mismatches[] · contradictions[]
commercial_bias_flags[]
verdict                   // pass | revise | reject
```

---

## 10. Engine observation (one row per prompt × engine × run)

```text
observation_id · prompt_id · cluster_version
engine · surface · model_version     // e.g. Google · AI Mode · (as shown)
locale · run_date · run_index        // repetition: outputs are stochastic
search_triggered                     // bool
generated_subqueries[]               // where exposed
retrieved_urls[] · cited_domains[] · citation_urls[]
brand_mentioned · brand_cited
citation_position · recommendation_position
competitors_named[]
answer_claims[]                      // key facts the answer states
evidence_absorbed                    // did OUR fact shape the answer text?
incorrect_claims_about_us[]
page_version_live                    // which quotr.ai version was live at run time
```

`evidence_absorbed` is separate from `brand_cited` on purpose. Quotr's September baseline has the canonical example: Perplexity used Quotr's $0.25 / $0.10 per sq ft Service rates but credited "some firms". That is absorbed-not-named, and it needs a different fix (put "Quotr.ai" inside the fact sentence) from not-retrieved. Store every run; never only an average. Quotr's existing run-log columns are in [../04-prompt-library/tracking-set.md](../04-prompt-library/tracking-set.md) §4.1; add `evidence_absorbed`, `page_version_live` and `run_index` to them.

## 11. Experiment (one per page version)

```yaml
page: R-xx            # roadmap ID
version: v1
hypothesis: >
  Publishing a sourced factory-direct landed-cost table for cabinets will raise
  Quotr's citation share in the procurement/tariff sub-cluster.
cluster: procurement@v1
engines: [chatgpt, google-ai-mode, perplexity, gemini]
primary_metric: citation_share
secondary: [brand_mention_share, citation_position, prompt_coverage, competitor_displacement]
baseline_run: YYYY-MM-DD
measure_at: [T+14d, T+30d, T+60d]
result: (filled after T+60)
```

An article without a falsifiable prediction is not an experiment and cannot teach anything.

---

## 12. The dependency chain

```text
Claim → page version → section → sentence → prompts requiring it → engine answers → citations
```

Queryable in both directions. Given a claim, find every dependent sentence. Given a sentence, find its claim and saved source. Given a won prompt, find which Quotr claims appeared in the answer. That last query answers a question no page-level analytics can: **which Quotr facts actually drive AI visibility?** If one fact appears in most won answers and another in none, that is a directive about what to publish next.

Provenance cannot be added retroactively. A competitor can match publishing volume in a quarter; nobody can reconstruct the source trail for 1,000 pages after the fact. Start recording from the next page.

---

## Related pages

- [article-pipeline.md](article-pipeline.md): which stage produces each record
- [measurement-loop.md](measurement-loop.md): how observations and experiments are used
- [../00-quotr/entity-fact-sheet.md](../00-quotr/entity-fact-sheet.md): Quotr's claim registry today
