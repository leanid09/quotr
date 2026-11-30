# Citability Signals: A Passage-Level Scoring Rubric

**What this page is for:** Sixteen signals for scoring any page or passage before it ships, split into two families. **AEO** asks: can a retriever lift one passage out of this page and have it stand alone as an answer? **GEO** asks: once lifted, is there anything in that passage worth citing? They are scored separately because the fix is different in each case.

**Last updated:** 2026-11-30

**Sources:** GEO OS citability scorer and its health report (signal list, fixes and the rationale for each). The ranking below is the order in which these signals were most often missing in a 38-note audit of that system; treat it as a starting priority for Quotr, not a measured law.

---

## 1. The signals, ranked by typical gain

| # | Signal | Family | The fix |
|---|---|---|---|
| 1 | **Evidence binding** | GEO | Put the source or claim ID in the **same block** as the number it supports |
| 2 | **Citations** | GEO | Link three or more distinct primary domains in the body |
| 3 | **Statistics** | GEO | Carry the number: magnitudes, units and dates, not "significantly" |
| 4 | **Freshness** | AEO | Re-verify and stamp `updated` / `last verified` within the page's volatility window |
| 5 | **Authority** | GEO | Real author or reviewer, outbound sources listed, confidence raised only when evidence holds |
| 6 | **Question headings** | AEO | Phrase at least a third of H2/H3s as the question a reader would type |
| 7 | **Quotation** | GEO | One verbatim, attributed quotation from a primary source |
| 8 | **Recency markers** | GEO | Write "as of <date>" next to any claim that can expire |
| 9 | **Answer lead** | AEO | Open with a standalone answer of 15–90 words, before any framing |
| 10 | **Passage length** | AEO | Split or merge paragraphs toward a 40–120-word band |
| 11 | **Structure** | AEO | Add a list or table wherever the prose is already enumerating |
| 12 | **Entities** | GEO | Name the products, companies, people and standards instead of "the platform" |
| 13 | **Chunk independence** | AEO | Resolve every "as mentioned above" / "the former": name the referent in the block |
| 14 | **Definitions** | AEO | State "X is a Y that Z" once for the page's main subject |
| 15 | **Heading scaffold** | AEO | One H1, three or more H2s, no skipped heading level |
| 16 | **Specificity** | GEO | Delete filler phrases and replace each with the specific fact it stood in for |

---

## 2. Why the top six matter

- **Evidence binding.** The highest-value and most-missed signal. A statistic whose source sits three paragraphs away is uncitable the moment the passage is lifted alone. For Quotr: the source for "$0.25 per sq ft" must sit in the same paragraph as the price, with "Quotr.ai" in the sentence.
- **Citations.** Outbound primary sourcing is the cheapest signal that a page is derived from evidence rather than from other summaries.
- **Statistics.** A quantified sentence is the most-lifted object in any source, because the generator can't paraphrase it away without losing the content.
- **Freshness.** An undated or stale page is discounted against a dated rival making the same claim. A tool may compute the next review date from volatility, but only a person who checked may stamp "last verified".
- **Authority.** Machine-readable provenance. Cheap to set, and it is what an extractor reads when the body has no byline.
- **Question headings.** Heading text is matched to the query before body prose. A question-shaped heading is a pre-matched query. Caution: rewriting a heading breaks any `#anchor` links pointing at it, so propose, don't auto-apply.

---

## 3. How to use it

**Score a page** 0–2 on each signal (0 missing, 1 partial, 2 present), separately for AEO (9 signals, max 18) and GEO (7 signals, max 14). A page strong on AEO and weak on GEO is well formatted but has nothing worth quoting: send it back to the information-gain gate, not to formatting. The reverse (good evidence, poor extractability) needs a structural edit only.

**Mechanical vs judgement.** Structure, heading scaffold, passage length and chunk independence can be checked and often fixed mechanically. Freshness stamps, authority, quotations and statistics need a judgement about the world, so a person makes them.

**Where it fits.** Run it at pipeline stage 7 (verification) on new pages and at the diagnosis step in [refresh-decision-rules.md](refresh-decision-rules.md) §4 on existing ones. It is compatible with the 0–24 rubric in [../06-playbooks/page-refresh-checklist.md](../06-playbooks/page-refresh-checklist.md) §4; use that rubric for the page-level decision and this one to find *which passages* to fix.

---

## Related pages

- [article-pipeline.md](article-pipeline.md) stage 6: writer rules that produce these signals by default
- [../06-playbooks/geo-writing-style-guide.md](../06-playbooks/geo-writing-style-guide.md): Quotr's 12 writing rules
- [../01-geo-fundamentals/signals-that-matter.md](../01-geo-fundamentals/signals-that-matter.md): evidence on which signals drive citations
