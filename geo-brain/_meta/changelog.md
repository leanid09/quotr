# Changelog

**What this page is for:** A dated record of every meaningful change to this knowledge brain: what changed, why, which files, and who checked it. Anyone updating the brain adds an entry here, newest first, using the template at the bottom.

**Last updated:** 2026-09-25

**Sources:** the QA and integration record in [qa-log.md](qa-log.md); the research files listed in [../sources.md](../sources.md).

---

## How to log a change

- Add a new entry **at the top** of "Entries" (newest first), using the template below.
- Log changes to facts, numbers, recommendations or structure. Typo fixes don't need an entry.
- If a **fact about Quotr** changed, say what the old and new values were and where the new value came from (Quotr sign-off, a live page, a re-test). Update [../00-quotr/entity-fact-sheet.md](../00-quotr/entity-fact-sheet.md) first, then the other pages.
- If a **TO CONFIRM** item was answered, remove it from the list in [qa-log.md](qa-log.md) §6 and note it here.
- After any edit session, run the link check (method in [qa-log.md](qa-log.md) §5) and record the result.

---

## Entries

### 2026-12-01 — Added ICP trends → GEO page

**Type:** Added
**Changed by:** GEO consultant
**Checked by:** not yet reviewed by Quotr

**What happened**
- Added [../08-action-plan/icp-trends-to-geo.md](../08-action-plan/icp-trends-to-geo.md): the 2026-12-01 billing "ICP trends" read (trials since 2026-06-01) and what it means for GEO.
- Key findings:
  - Company-email trials end up as retained customers about 3x as often as free-email trials (16% vs 5% of trials).
  - Only 20 of 56 paying accounts (36%) that have had 30 days are still active.
  - Plus Monthly keeps 17%; Plus Yearly brings in the most cash per trial.
  - The trade split is too small to act on.
- GEO changes recommended:
  - Weight prompts and content toward firm-level buying questions.
  - Make annual the headline price in machine-readable spots.
  - Add a "who Quotr is for" page.
  - Source reviews from retained company-email customers.
  - Judge GEO on retained company-email trials from AI referrals.
- Added README map row; page count 68 → 69.

**Facts touched**
- Billing confirms a Plus Yearly plan exists (fact sheet open question 7). The annual prices ($828 Lite, $2,999 Plus per seat per year) come from Quotr blog copy and remain **TO CONFIRM**. The fact sheet is not changed yet.

### 2026-09-25 — Brain created (v1.0)

**Type:** Created
**Changed by:** research and writing team; integration and final edit pass
**Checked by:** five section QA passes, then an integrator pass (see [qa-log.md](qa-log.md))

**What happened**
- Created the Quotr.ai GEO knowledge brain from the September 2026 research audit: 63 pages in nine topic folders (`00-quotr` to `08-action-plan`), including 12 page templates and 7 off-site playbooks.
- Added the root files: [../README.md](../README.md) (start here), [../ai-context-pack.md](../ai-context-pack.md) (AI briefing, about 1,750 words) and [../sources.md](../sources.md) (about 950 unique outside sources, grouped by type).
- Added this `_meta` folder: [qa-log.md](qa-log.md) and this changelog.

**Baseline facts recorded** (all as of 2026-09-25; Perplexity was the only engine tested)
- Quotr named in 1 of 32 unbranded Perplexity questions (about 3%); STACK, PlanSwift and Buildxact named in 10 each.
- A quotr.ai page appeared in the source list of 6 of 32 answers (cited in the answer text of 4).
- Live pricing: Lite $79.90 and Plus $299.90 per seat per month, Enterprise custom, 7-day trial; retired Solo/Team pricing still on about 13 Quotr URLs and in llms.txt.
- Site content: 96 blog posts, 55 dictionary terms, 23 trade pages, 6 tutorials, 4 case studies.
- G2 owns Capterra, GetApp and Software Advice (deal announced January 2026).

**Corrections made during QA** (summary; full list in [qa-log.md](qa-log.md))
- Applied the two fact-check files everywhere: three confirmed outside pages naming Quotr (Nomic, Octopus Builds, ForesightIQ; none independent), the "$190K" figure credited to Perplexity (not PitchBook), STACK review counts (Capterra about 1,400; G2 under 100), PlanSwift owned by ConstructConnect, and G2 ownership of the Gartner review sites.
- Aligned the monthly test cadence (four engine runs monthly; Claude and Copilot quarterly; a full six-tool baseline in October 2026) and the two meanings of "cited" (6 of 32 in the source list, 4 of 32 in the answer text).
- Labelled single-session test results, unverified third-party claims and figures that were not re-checked.
- Converted 294 plain-text references to the research notes into working links; the final link check found 0 broken relative links.

**Files affected:** all.

**Open items carried forward:** the TO CONFIRM list in [qa-log.md](qa-log.md) §6.

---

## Template for future entries

Copy this block to the top of "Entries" and fill it in.

```
### YYYY-MM-DD — [short title, e.g. "October tracking run" or "HQ confirmed as San Francisco"]

**Type:** Fact update / New test results / New page / Page rewrite / Structure / Link fixes / Other
**Changed by:** [name]
**Checked by:** [name, or "not yet checked"]

**What changed**
- [One line per change. For a fact: old value → new value, and the source (Quotr sign-off, live page URL, test run ID).]

**Why**
- [Reason: Quotr confirmed a fact, a page on quotr.ai changed, a new monthly test, a new study, a correction.]

**Files affected**
- [relative/path/to/file.md] (section)

**TO CONFIRM items resolved or added**
- [Item, and whether it was resolved or newly added to qa-log.md §6.]

**Link check:** [number] broken relative links after this change.
```

---

## Related pages

- [qa-log.md](qa-log.md) — the 2026-09-25 QA record, link-check method and the TO CONFIRM list
- [../README.md](../README.md) — the monthly maintenance routine
- [../00-quotr/entity-fact-sheet.md](../00-quotr/entity-fact-sheet.md) — update this first when a Quotr fact changes
- [../04-prompt-library/tracking-set.md](../04-prompt-library/tracking-set.md) — the monthly test whose results you log here
