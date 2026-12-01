---
type: hub
description: 'Every Quotr claim as a record (CLM-###): the exact sentence from its live source, today''s live check, and every blog sentence that depends on it.'
aliases:
- Claims
- Claim ledger
last_verified: 2026-12-01
verify_every_days: 30
cssclasses:
- wide
---
# Claim registry

> [!abstract] What this page is for
> The registry behind the [[Entity fact sheet]]. Every claim Quotr makes or relies on is one note (CLM-001 … CLM-068), with its source, the **exact sentence** from that source, a saved copy of the page, and the list of **blog sentences that depend on it**. It is task OS-1 of the [[GEO OS]] ([[Rollout for Quotr]]) and the "claim → page → sentence" chain from [[Claim ledger and records]].

> [!info]- Sources
> Claim IDs and wording: the Claim Ledger tab of the Content OS workbook (`content-os/Quotr_Intelligence_OS_v2.xlsx`, 67 claims). Live sources re-fetched on 2026-12-01 and saved in `research_notes/source-snapshots/2026-12-01/` (27 files). Blog: the Quotr blog source (`Quotr-GEO-AEO` repository, `blog/src/content/blog/`, snapshot of Quotr-io/Quotr_Blog at c67ba75): 112 published posts swept.

---

## The short version (2026-12-01)

- **68 claims** in the registry: 38 in review, 20 TO CONFIRM, 8 never-use, 2 changed. **None is signed off by Quotr yet.**
- **48 claims have an exact source sentence** checked mechanically against a saved copy of the page. 20 still need a primary source ([[Claims.base#Needs a source|Needs a source]]).
- **The live site changed since September.** Pricing now opens on annual billing (Lite $828/yr, Plus $2,999/yr; monthly $79.90/$299.90 unchanged), a 30-day holiday trial runs until Jan 15, the Plus plan no longer lists 2,000 sq ft of takeoff credits, and a fifth case study (CIS) is live. The fact sheet is updated with sources.
- **Fixed since September:** llms.txt and the pricing page no longer carry the retired Solo/Team pricing, and no blog post states it.
- **Still live on quotr.ai and rejected:** "a procurement program, not software or estimating services" (homepage), "roughly a 1% acceptance rate" (/disambiguation/), "easily integrates" and "industry-standard encryption" (/faq/).
- **The blog depends on the registry everywhere:** 1,048 sentences in 112 posts state a registered claim. **208 sentences in 74 posts are flagged** (rejected wording, a wrong value, or a TO CONFIRM fact stated as settled).

## What the blog sweep found

| Rank | Problem | Claim | Flagged sentences | Posts |
|---|---|---|---|---|
| 1 | Headquarters stated as settled ("based in San Francisco" in the boilerplate; 6 posts say Berkeley) | [[CLM-044 Headquarters city\|CLM-044]] | 57 | 54 |
| 2 | Material savings % stated as fact (40–55%, 40–50%, up to 50%) | [[CLM-048 Material savings percentage\|CLM-048]] | 39 | 18 |
| 3 | Factory count stated as fact (50+ verified, 220+, 30+ audited) | [[CLM-047 Factory network size\|CLM-047]] | 21 | 15 |
| 4 | "$1.2B+ estimated" and "300+ projects" with no counting method | [[CLM-053 $1.2B estimated and 300+ projects a month\|CLM-053]] | 15 | 5 |
| 5 | **PlanSwift called a Trimble product** ("PlanSwift (Trimble)", "confirm with Trimble"). It is ConstructConnect's | [[CLM-032 PlanSwift owned by ConstructConnect\|CLM-032]] | 14 | 7 |
| 6 | Service turnaround as "24 hours" or "72 hours" | [[CLM-049 Service turnaround\|CLM-049]] | 12 | 22 |
| 7 | "Up to 80%", "up to 90% faster", "10x faster" | [[CLM-064 Up to 80% and 90% faster\|CLM-064]] | 12 | 6 |
| 8 | 95–99% accuracy **without** the "internal benchmarking" label | [[CLM-051 AI takeoff accuracy 95-99%\|CLM-051]] | 11 | 41 |
| 9 | **Three seed amounts** ($3.5M, $4M, $200K) and a **"Lava Ventures" typo** | [[CLM-046 Funding amount\|CLM-046]], [[CLM-016 Investors\|CLM-016]] | 12 | 5 |
| 10 | "Runs in the browser on Mac or PC, no install" | [[CLM-056 Runs in a browser\|CLM-056]] | 6 | 7 |

Full post-by-post fix queue: [[Blog claim sweep]]. Every sentence of BP-01 to BP-10 was also checked by hand: [[Sentence audit 2026-12]].

> [!warning] Two decisions remove two thirds of the flags
> Headquarters (Q-01), savings % (Q-10) and factory count (Q-09) account for 117 of the 208 flagged sentences. Once Quotr picks one value for each, update the fact sheet and the claim note, change the claim's pattern in the sweep script, and most of those sentences turn from "blocked" into "ok" or a one-word fix.

---

## Fix first

![[Claims.base#Fix first]]

## Live site problems

![[Claims.base#Live site problems]]

## All claims

![[Claims.base#All claims]]

---

## How it works

### Statuses

| Status | Meaning | Can it be published? |
|---|---|---|
| `confirmed` | A named Quotr person signed it off | Yes |
| `in-review` | Sourced, with the exact sentence; waiting for sign-off | Yes, with its notes (attribution, disclosure) |
| `changed` | The live source no longer matches the September wording; the note shows the new wording | After the fact sheet change is approved |
| `to-confirm` | Sources disagree or there is no evidence | **No.** Leave it out or write [TO CONFIRM] |
| `never-use` | Rejected wording | **Never** |
| `dropped` | No longer relevant (for example an expired offer) | No |

### Live check values

`matches` · `changed` · `still-conflicting` (live sources still disagree) · `still-live` (rejected wording is still on quotr.ai) · `not-found` · `not-checked` (no fetchable primary source yet).

### The exact-sentence rule

`verbatim` must be an **exact substring** of the saved copy in `snapshot`. The sweep script checks this every run and reports any miss. A copy is never edited: when a source changes, save a new dated copy and point the claim at it.

### Blog verdicts

| Verdict | Meaning |
|---|---|
| ok | The sentence states the registered claim. The post now depends on it: if the claim changes, this post must change |
| conflict | The sentence states a different value |
| blocked | The sentence states a TO CONFIRM fact as settled |
| never-use | Rejected wording |
| review | Mentions the topic; a person decides |

Patterns are regular expressions inside the script, so they can miss unusual wording or over-match. Treat the sweep as a fast first pass, not a proof.

---

## Routines

**When a Quotr fact changes or is decided** (this is the `SITE_CONTRADICTION` trigger from [[Measurement loop]]):

1. Change it in the [[Entity fact sheet]] first, with its source.
2. Update the claim note: `claim`, `status`, a new saved copy and `verbatim` if the source changed. If an open question is answered, follow rule 8 in the vault rules.
3. Ask a developer (or an AI helper) to update the claim's patterns in `.claude/scripts/claim_sweep.py` and re-run it. Every blog sentence that now disagrees shows up as `conflict` in [[Blog claim sweep]].
4. Log it in [[Changelog]].

**Monthly** (with the tracking run): re-fetch the quotr.ai pages, save new copies, update `live_check`, re-run the sweep, and work the top of the fix queue.

**Running the sweep:**

```bash
python3 .claude/scripts/claim_sweep.py --blog <path to the blog repository>/src/content/blog
```

The blog lives in its own repository. Blog fixes are made there (see its `post-formatting-doc.md`); a push to its `main` deploys to production, so blog edits go through a pull request.

---

## Related pages

- [[Entity fact sheet]] · [[Open questions.base|Open questions]] · [[Blog claim sweep]] · [[Blog health audit]]
- [[Claim ledger and records]] · [[Principles and gates]] · [[Rollout for Quotr]]
