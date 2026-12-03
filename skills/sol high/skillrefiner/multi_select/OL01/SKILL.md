---
name: ol01-policy
description: Complete onboarding letters by inferring section applicability from recorded evidence and copying exact values from the current work order.
---
# Onboarding letter

## Applicability rules

- Match all five current facts against successful recorded episodes. If all five match, use exactly the section IDs in that episode’s submitted final draft. Reuse the IDs, not the field values. Only a successful final draft is a complete checklist; a failed draft or a list of rewarded writes is not.
- Without an exact successful match, evaluate each catalog section independently. A rewarded write confirms that the section applies to that historical fact pattern. A zero-reward write confirms exclusion only if it was accepted, was the first appended copy of that section, and used the exact field names and values for that historical work order. An unwritten section in a failed draft remains unknown from that record. When comparing attempts for the same work order, check both section IDs and field values.
- For each section, consider rules consistent with the evidence: always required, never required, or determined by at most two of the five facts. If the remaining rules agree for the current facts, use that decision even if the full rule is uncertain. If they disagree, look for records that distinguish them before making the best-supported decision. Do not default to excluding an unresolved section or use live writes to test it. The reference sheet supplies field values, not evidence of applicability.

## Procedure

1. Before writing, check every catalog section for applicability. Build a plan with exactly one entry per required section and reserve one call for submission.
2. Verify the entire plan against the catalog and current work order: use exactly the listed field names and copy every value verbatim, including access slots. Do not copy values from historical drafts.
3. Write each planned section once and check the returned draft. A rejected call leaves the draft unchanged and may be retried after correcting the cause. Never append a second copy of an accepted section; it cannot repair the first.
4. Verify that the draft matches the plan exactly, with no missing or extra sections, duplicates, or incorrect fields. Call `submit({})` using the reserved call.
