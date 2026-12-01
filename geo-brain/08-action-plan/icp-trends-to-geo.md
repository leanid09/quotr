# ICP Trends from Billing, and What They Mean for GEO

**What this page is for:** Records the December 2026 billing read on which trials turn into customers who stay, separates what the data proves from what it only suggests, and translates it into GEO/AEO decisions: who to target in AI answers, which pricing facts machines should repeat, what proof to collect, and how to judge GEO by retained customers instead of mentions.

**Last updated:** 2026-12-01

**Sources:** Quotr admin billing analytics, "ICP trends" table (refreshed 2026-12-01, trials since 2026-06-01); monthly pricing in [../00-quotr/entity-fact-sheet.md](../00-quotr/entity-fact-sheet.md); annual prices ($828 Lite, $2,999 Plus per seat per year) from Quotr's own blog FAQ copy, **TO CONFIRM with Quotr** (the billing data confirms a Plus Yearly plan exists, which partly answers fact sheet open question 7); stale-pricing finding in [../02-current-state/website-audit.md](../02-current-state/website-audit.md) and [30-60-90-plan.md](30-60-90-plan.md).

---

## 1. The data (as shared, 2026-12-01)

"Kept at 30 days" counts paid accounts that converted at least 30 days ago **and are still active today**. Past-due accounts count as lost. This definition is stricter than the November 19 version, so the two sets of figures are not directly comparable.

| Segment | Trials | Trial→paid | Kept at 30 days |
|---|---|---|---|
| Company email | 128 | 28% | 58% (14 of 24) |
| Free email | 155 | 27% | 19% (6 of 32) |
| Electrical (from name, estimate) | 23 | 39% | 50% (3 of 6) |
| GC / builder / remodel (from name, estimate) | 66 | 37% | 35% (7 of 20) |
| Plus Monthly ($299.90/mo) | 129 | 29% | 17% (5 of 30) |
| Plus Yearly ($2,999/yr) | 85 | 13% | 86% (6 of 7) |
| Lite Monthly ($79.90/mo) | 37 | 58% | 54% (7 of 13) |

**Headline the table doesn't label:** across all segments, only **20 of 56 paying accounts (36%)** that have had 30 days are still active. Even the best segment (company email) loses about 4 in 10. Better targeting can lift the blended figure toward the mid-50s at most; the rest is a retention, onboarding, billing or pricing problem.

Volume context: 283 trials in six months is about **47 trials a month**, roughly 3–4 retained customers a month.

---

## 2. What is solid, what is likely, what is noise

| Signal | Evidence | Verdict |
|---|---|---|
| Company email retains about 3x better than free email | 14/24 vs 6/32; difference is statistically significant (p < 0.01) | **Known.** Act on it. |
| A company-email trial is worth about 3x a free-email trial | 28% × 58% = 16% of trials end up retained, vs 27% × 19% = 5% | **Known.** |
| Lite retains better than Plus Monthly | 7/13 vs 5/30 | **Likely**, but the size of the gap is overstated (section 3). |
| Plus Yearly "86% kept" | 6/7 | **Meaningless so far.** Annual accounts cannot lapse before month 12. |
| Electrical beats GC/remodel | 3/6 vs 7/20; the 95% range on 3/6 is roughly 20–80% | **Noise.** Needs about 3 more months of data. |

---

## 3. Two measurement traps

1. **Yearly plans can't show churn yet.** Nobody on an annual plan can go past due or lapse before month 12, so the only real yearly signal before June 2027 is refunds. This also affects the email split: if company-email payers lean toward yearly, their 58% is inflated. **Re-cut company vs free email on monthly plans only.**
2. **"Still active today" gives each cohort a different amount of time to churn.** Plus Monthly payers from June have had up to 5 months to leave. Lite launched with the 2026-09-14 pricing change, so its payers have had only about 1–2.5 months. **Compare Lite and Plus Monthly only on conversions after 2026-09-14** before trusting the gap.

---

## 4. Rank plans by money per trial, not conversion or retention

Estimates, using list prices and the paid counts implied by the table. Treat them as rough.

| Plan | Cash per trial to date (est.) | Retained MRR per trial | How it was estimated |
|---|---|---|---|
| Plus Yearly | **~$350–390** | Unknown until June 2027 renewals | ~11 paid × $2,999 ÷ 85 trials; low end assumes the one lost account was refunded |
| Plus Monthly | ~$120–150 | ~$15 | ~37 paid, ~57 paid months × $299.90 ÷ 129 trials; 4.9% of trials retained × $299.90 |
| Lite Monthly | ~$65 (younger cohort) | ~$25 | ~21 paid, ~31 paid months × $79.90 ÷ 37 trials; 31% of trials retained × $79.90 |

**Read:**
- **Plus Yearly is the best plan by cash per trial**, even though only 13% convert.
- **Plus Monthly is where customers are lost:** 46% of plan trials, and 25 of the 30 payers who've had 30 days are gone.
- Two likely causes, and they need different fixes:
  - People pay $299.90 once for a single bid and leave. This is a value or pricing fix.
  - $300 charges fail on personal cards. This is a failed-payment recovery fix.
- **Unknown until billing is split into canceled, past due and refunded:** which of these two causes it is.

---

## 5. What this means for GEO/AEO

### Who to win in AI answers
- **Aim at established firms with their own email domain, not one-bid users.** Weight prompt tracking and new content toward firm-level buying questions. Examples:
  - "takeoff software for electrical subcontractors"
  - "PlanSwift alternative"
  - "estimating software for GCs"
  - "Bluebeam vs …"

  Add or re-weight these in [../04-prompt-library/tracking-set.md](../04-prompt-library/tracking-set.md).
- **Pause new DIY and one-off-job content.** Questions like "how to estimate my bathroom remodel" probably bring the free-email users who pay once and leave. This is likely, not proven, and section 7 lists the test. Keep the glossary and top-of-funnel pages that exist; don't add more until retention improves.
- **Keep GC/remodel and electrical as the lead trade targets, but don't reshuffle the trade plan on this data.** Electrical is 3 of 6 accounts.

### Pricing facts machines repeat
- **The stale "$299.90 entry" pricing is now a revenue problem, not just an accuracy problem.** It likely anchors buyers on Plus Monthly, the plan that keeps 17%. If the ~13 old URLs and llms.txt still carry Solo/Team pricing, fixing them stays task #1 (see [30-60-90-plan.md](30-60-90-plan.md)).
- **Make annual the headline price everywhere machines read it:** pricing page, FAQ answers and schema, llms.txt, and [../00-quotr/entity-fact-sheet.md](../00-quotr/entity-fact-sheet.md). Suggested lines:
  - "Plus $2,999/yr (about $600 less than $299.90 × 12)"
  - "Lite from $79.90/mo"
- **List monthly and annual as separate prices in the pricing schema** (see [../06-playbooks/schema-markup-kit.md](../06-playbooks/schema-markup-kit.md)), so AI answers can quote the annual option instead of only "$299.90/month".

### Fit and direct answers
- **Publish a "Who Quotr is for / not for" page.** It should answer "Is Quotr worth it for a small contractor?" plainly: Plus for firms bidding weekly, Lite for solo or occasional bids. AI engines reuse clear fit statements, and the page steers poor-fit buyers to Lite before they sign up for Plus and churn.
- **Answer "Can I cancel?" and "Is there a per-project option?" directly.** If the cancel interviews confirm one-job usage, the answer is Lite (or a per-project offer, if Quotr adds one).

### Proof
- **Ask the 14 retained company-email customers for G2 reviews and case studies first.** They are the ICP and they stayed, and reviews from real firms are what AI engines cite on "best X" lists. Ask while they're active.
- **Use numbers in case studies:** bids per week, hours saved per takeoff, win rate. Prioritize GC/remodel and electrical firms to match the content targets.

### Measurement
- **Tag every trial that comes from an AI answer** in HubSpot: referrers chatgpt.com, perplexity.ai, gemini.google.com and copilot.microsoft.com, plus a "how did you hear about us" field. Add **"AI referral"** as a row in the ICP trends table.
- **Judge GEO on retained company-email trials that came from AI, not on mentions, citations or traffic.** If AI-referred trials lean free-email and Plus Monthly, GEO is just sending more people into the plan that loses them.
- **Re-run the multi-engine AI visibility check monthly** on the firm-level questions above. The 2026-09-25 baseline covered Perplexity only.

### Ignore for now
- More top-of-funnel and DIY posts.
- Changing trade priorities based on 6 accounts.
- AI mention counts as the success metric.

---

## 6. Non-GEO actions that change what GEO should optimize for

In order:

1. **Split the 36 lost accounts into canceled, past due and refunded.**
   - If past due is a big share, better failed-payment recovery fixes it with no product work: Stripe retries plus card-update emails and texts. As a rough benchmark, these often win back 30%+ of failed payments.
   - If most canceled, it's a value or pricing problem.
2. **Re-cut the data:**
   - Company vs free email on monthly plans only.
   - Lite vs Plus Monthly on conversions after 2026-09-14.
3. **Change the pricing page** (easy to undo, so move fast):
   - Make annual the default and move Plus Monthly to second place.
   - Put free-email signups on Lite.
   - Have someone contact company-email signups within an hour and offer annual.
4. **Make "company-email trial" the conversion event your ads optimize for, and add it as a HubSpot lead-score property.** These trials are worth about 3x as much, so bid accordingly.
5. **Ask the 25 lost Plus Monthly accounts directly: "What made you cancel?"** Five answers will show whether this is one-job usage (pointing to per-project pricing or credit packs) or a missing feature.

---

## 7. Open questions (TO CONFIRM)

- Confirm annual list prices ($828 Lite, $2,999 Plus per seat per year) and add them to [../00-quotr/entity-fact-sheet.md](../00-quotr/entity-fact-sheet.md) before publishing them anywhere. The cash-per-trial estimates in section 4 assume $2,999.
- What share of the 36 lost accounts is past due vs canceled vs refunded?
- Company vs free email retention on **monthly plans only**.
- Lite vs Plus Monthly retention for conversions **after 2026-09-14** only.
- Is a card required to start the trial? If trials auto-convert, part of "trial→paid" is people who forgot to cancel, which would explain a good part of the Plus Monthly drop-off.
- Do AI-referred trials skew toward company or free email? Needs the HubSpot tagging above before anyone can answer it.
- Test for the DIY-content hypothesis: compare the email-domain mix of trials whose first visit landed on DIY or glossary pages vs those that landed on comparison or trade pages.
