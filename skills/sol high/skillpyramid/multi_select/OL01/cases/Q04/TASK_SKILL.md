# Infer and Draft Onboarding Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an onboarding letter with exactly one copy of each required section, no extras, and verbatim field values from the current work order. Decide section eligibility separately from field accuracy.

## Possible Strategies
- Read all five flags: `cohort_training` means the employee will attend cohort training; `company_equipment` means the company will issue equipment; `cross_city_move` means the employee is moving from another city; `support_requested` means the employee requested relocation support; and `normally_remote` means the employee usually works remotely. Use the full work order, not just the flags mentioned in the task summary.
- A successful historical draft with the same profile under the same policy establishes the exact required section set. Reuse its inclusion decisions, not its field values.
- Otherwise, evaluate each section independently. Test both constant rules and every Boolean truth table over one or two of the five flags. Discard rules that contradict verified evidence. If all surviving rules agree for the current profile, use that decision even if the general rule is not unique. If they disagree, seek stronger evidence before appending that section. If none survive, recheck the flags, schemas, and historical labels.

## Retrieved Lessons
A successful historical draft labels every catalog section: present sections were required, and omitted sections were not. A reward of 1 identifies a required section whose first appended copy was correct. A reward of 0 identifies an excluded section only when the write was accepted, was the first appended copy of that ID in the episode, and had exactly the correct keys and values. Wrong values, duplicates, rejected calls, and submission rewards do not establish exclusion. An unwritten section in a failed attempt has no step label. When attempts share a work order, compare both the IDs and field values.

The retrieved onboarding evidence supports the following rules and field mappings. Use them when the evidence applies to the current company policy, and check the mappings against the current catalog when available.

- `a` — always required; `position`, `start_date`.
- `b` — always required; `contact_name`, `contact_email`.
- `c` — required when `cohort_training` is true; `training_session`, `training_date`.
- `d` — required when `company_equipment` is true; `handover_method`, `handover_date`.
- `e` — required only when both `cross_city_move` and `support_requested` are true; `relocation_contact`, `relocation_deadline`.
- `f` — required when `normally_remote` is true; `access_slot`.
- `x` and `y` — never required under this policy, even when `referral_code` and `benefit_name` are populated.

For Q04, only training and company equipment are true, so the supported plan is `a`, `b`, `c`, and `d`.

## Execution Checklist
1. Confirm the company, work order, five flags, and section schemas. Determine the required IDs before drafting. For each selected ID, prepare exactly its catalog keys and copy the current reference strings without reformatting dates, times, or other values.
2. Compare the plan with the latest draft. Check that the draft is open and that `calls_left` covers all missing sections plus one submission. The episode starts with 12 calls, and rejected calls consume budget.
3. When the environment exposes drafting operations, append each missing required section once, in any order. After each attempt, inspect `ok`, `draft`, `status`, and `calls_left`. If rejected, check the error and confirm the draft is unchanged; retry with corrected inputs only if the draft is still open and the budget still covers all remaining steps.
4. Before submission, compare the entire open draft against the plan: every required ID appears once, no excluded IDs appear, and every field key and string matches the current catalog and reference. Submit only after this check, then verify that the status is `submitted`. This confirms submission, not the hidden grade.

## Cautions
Reference values are supplied even for excluded sections. Do not use field presence or intuitive section names to infer eligibility. A failed episode alone does not diagnose the error. Live rewards are hidden, and an accepted append does not confirm that the section belongs or that its values are correct. Do not test eligibility by appending a section: accepted copies cannot be edited or removed, and a correct second copy does not repair a wrong first copy. If the action space is empty, keep the plan ready without inventing operations.

Current observations and environment feedback always override this skill.