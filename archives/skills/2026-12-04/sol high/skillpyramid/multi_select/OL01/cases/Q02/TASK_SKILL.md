# Infer and Verify an Onboarding Letter

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which sections the employee needs, then verify that the letter contains exactly one copy of each required section, with the catalog’s exact field names and the current work order’s verbatim strings.

## Possible Strategies
Separate **whether a section belongs** from **whether its fields are correct**. A successful historical letter for the same company and all five matching flags establishes the exact section set, but its field values do not carry forward. Otherwise, infer each section’s rule independently. Consider both constants and every Boolean truth table over one or two of the five attributes. Reject rules that contradict verified labels. If all surviving rules agree on the current profile, use that decision even if they differ on other profiles. If they disagree, seek more evidence; if none survive, recheck the labels, flags, and applicability of the history.

## Retrieved Lessons
The history summarized in `infer-and-draft-onboarding-sections` supports these rules and field mappings. Use them when that history applies to the current company, and check the mappings against any current catalog.

- `a` is always required: `position`, `start_date`.
- `b` is always required: `contact_name`, `contact_email`.
- `c` requires `cohort_training`: `training_session`, `training_date`.
- `d` requires `company_equipment`: `handover_method`, `handover_date`.
- `e` requires both `cross_city_move` and `support_requested`: `relocation_contact`, `relocation_deadline`.
- `f` requires `normally_remote`: `access_slot`.
- `x` (`referral_code`) and `y` (`benefit_name`) are never required under this policy.

Under these rules, a cohort-only profile selects `a`, `b`, and `c`. The initial observation supplies the current flags and reference strings, not an independent catalog or policy check.

A successful historical final draft labels every catalog section: present means required; absent means excluded. In any historical episode, a reward of 1 confirms inclusion. A reward of 0 confirms exclusion only for an accepted first copy whose keys and values exactly match that episode’s catalog and reference. A rejected attempt is not an appended copy. A duplicate, incorrect value, submission, or omission from a failed draft gives no inclusion or exclusion label. If a failed draft contained only distinct, correct copies of confirmed required sections, at least one required section was omitted, but the failure does not identify it. When comparing attempts on the same work order, compare both section IDs and field strings.

## Execution Checklist
1. Read all five flags from the work order: cohort attendance, company-issued equipment, a move from another city, a request for relocation support, and usually working remotely. Do not infer one flag from another or rely on the short profile description alone.
2. Resolve each catalog section’s eligibility before adding anything. For every required section, pair exactly the listed keys with the current reference strings. Preserve punctuation, casing, spacing, date formats, and time zones.
3. Check the whole plan against the draft and call budget. The episode starts with an empty draft and allows 12 calls. Reserve one call for submission; count rejected attempts against the remaining budget.
4. After each attempted addition, check acceptance, the complete returned draft, the remaining calls, and whether the episode is still open. A rejection leaves the draft unchanged; retry only after correcting the issue and confirming the remaining budget covers all missing sections and submission.
5. Before submission, verify every required ID appears exactly once, no other ID appears, and every entry has precisely the expected keys and strings. Order does not matter. Afterward, check for submitted status without treating it as evidence of the hidden grade.

## Cautions
Reference values exist even for excluded sections. Their presence does not prove applicability or establish a catalog ID. Live rewards are hidden, so do not add speculative sections to test the policy. Acceptance confirms only that an entry was appended. Accepted entries cannot be edited or removed, and adding a correct second copy does not repair a wrong first copy.

Current observations and environment feedback always override this skill.