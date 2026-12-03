# Infer Onboarding Letter Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Infer the fixed inclusion rule for each catalog section, then prepare a letter containing exactly one copy of each required section with the current work order’s verbatim field values.

## Possible Strategies
- Read the five flags in a consistent order: `cohort_training` (will attend), `company_equipment` (will receive company equipment), `cross_city_move` (moving from another city), `support_requested` (requested relocation support), and `normally_remote` (usually works remotely).
- Use a successful historical draft for the same flag profile as an exact section set. If no such draft exists, label the historical evidence and test each catalog section independently. Consider both constant rules and every Boolean truth table over one or two flags, not just positive conditions or conjunctions. Discard rules that contradict confirmed labels.
- Decide a section’s inclusion when all surviving rules give the same answer for the current flags, even if they differ on other profiles. If the rules disagree on the current profile, seek stronger supplied evidence before committing. If no rule survives, recheck the flags, field comparisons, and evidence labels.

## Retrieved Lessons
The evidence method from `infer-and-draft-onboarding-sections` separates section eligibility from field correctness:

- A successful final draft labels every catalog section: included means required; omitted means excluded. Compare both section IDs and exact field values when attempts share a work order.
- A historical reward of 1 confirms that the section was required and that its first appended copy was correct. A reward of 0 confirms exclusion **only** for an accepted first copy whose field names and values exactly match that episode’s catalog and reference. Wrong fields, duplicates, rejections, and submission rewards provide no exclusion label. A section unwritten in a failed episode is unlabeled.
- Failure alone does not identify a mistake. If a failed final draft consists entirely of distinct, confirmed-correct required sections, at least one required section was missing, but the failure does not identify it.

The retrieved historical evidence supports the following policy and field mapping. Use it for the same company policy and check the field keys against the current catalog when supplied:

- `a` — always required: `position`, `start_date`.
- `b` — always required: `contact_name`, `contact_email`.
- `c` — required when cohort training is planned: `training_session`, `training_date`.
- `d` — required when the company issues equipment: `handover_method`, `handover_date`.
- `e` — required only when the employee is moving from another city **and** requested relocation support: `relocation_contact`, `relocation_deadline`.
- `f` — required when the employee normally works remotely: `access_slot`.
- `x` and `y` — never required under this policy: `referral_code` and `benefit_name`, respectively.

For the supplied Q11 profile, these rules select `a`, `b`, `d`, and `f`. The move does not trigger `e` because relocation support was not requested.

## Execution Checklist
1. Read the current flags, reference strings, draft, and call budget. Use the current catalog and applicable historical evidence to settle inclusion before changing the draft.
2. Prepare the full section plan. For each selected ID, use exactly its cataloged field keys and copy the corresponding strings from the **current** reference without reformatting dates, times, or other values. Check that the remaining calls cover every outstanding section plus one for submission.
3. Add each planned section only once and only while the draft is open. After every attempt, check `ok`, the complete `draft`, `status`, and `calls_left`. A rejection consumes a call but leaves the draft unchanged; correct its cause before retrying, and retry only if the remaining budget still covers the plan and submission.
4. Before submission, verify the whole draft against the plan: exactly one copy of each required section, no extras, and exact field keys and string values. Order does not matter. After submission, confirm `submitted` status without treating it as evidence of the hidden grade.

## Cautions
A reference value can exist for an excluded section. Do not guess from field names, carry over historical values, or probe eligibility with live writes: live rewards are hidden, and acceptance does not prove correctness. An accepted wrong copy cannot be edited or removed, and adding a correct copy creates a duplicate rather than repairing it. With no current action space supplied, this checklist specifies decisions and state checks rather than tool syntax.

Current observations and environment feedback always override this skill.