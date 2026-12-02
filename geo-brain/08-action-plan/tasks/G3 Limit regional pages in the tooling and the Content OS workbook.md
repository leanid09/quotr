---
type: task
id: G3
task: Limit regional pages in the tooling and the Content OS workbook to the eight ranked candidates
phase: Days 61–90 (Dec 2026)
month: 2026-12
rank: 31.6
owner: GEO consultant
effort: S
impact: M
depends_on_text: None for the tooling; consultant sign-off for the workbook rows
status: doing
done_when: The planner proposes location pages only for gated places, and the workbook's Regional GEO rows match the shortlist
---
# G3. Limit regional pages in the tooling and the Content OS workbook

- **What:** Stop the tools from proposing place pages the plan forbids.
  - gtm-flywheel (`Quotr-GEO-AEO/gtm-flywheel/config/entities.yaml`): only California stays an active location; Texas, Florida, Arizona and Illinois are parked until [[G1 Send Quotr the geography data request|G1]] shows data for them. Done on 2026-12-02 (branch `claude/awesome-euler-iqoz7a`).
  - Content OS workbook: 26 of 195 rows are "Regional GEO". Cut them to the eight candidates in [[Geographic GEO for Quotr#Ranked shortlist: eight candidates, three ship first]] and mark the rest dropped. Not done yet: the workbook is rebuilt from `content-os/build/`, and cutting rows changes the 13-week schedule, so it needs the consultant's sign-off.
- **Why (evidence):** Google's spam policy names region and city pages that "funnel users to one page" as doorways, and its AI-features guidance treats pages built for query variations as scaled content abuse ([[Geographic GEO for Quotr]]).
- **Owner:** GEO consultant.
- **Effort / Impact:** S / M.
- **Done when:** both parts are done.

---

Part of [[30-60-90 plan#Days 61–90 (about December 2026): publish what only Quotr can publish|30-60-90 plan › Days 61–90]]
