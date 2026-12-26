# Infer and Verify Onboarding Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which catalog sections the company’s fixed policy requires, then assemble a letter with exactly one copy of each required section and verbatim field values from the current work order.

## Possible Strategies
- If a successful historical attempt has the same five profile flags under the same policy, use its exact section set, but not its field values.
- Otherwise, evaluate each section independently. Consider both constant rules and all Boolean truth tables over one or two profile flags. Eliminate rules that contradict verified evidence. If all surviving rules agree on the current profile, use that decision even if they disagree elsewhere. If they disagree on the current profile, look for stronger evidence before committing the section. If no rule survives, recheck the historical profiles, field comparisons, and evidence labels.

## Retrieved Lessons
The skill `infer-and-draft-onboarding-sections` separates eligibility evidence from field accuracy. A successful final draft labels every catalog section: included sections are required and omitted sections are not. A reward of 1 confirms a required section and a correct first append. A reward of 0 proves exclusion only for an accepted first append whose field names and values exactly match that episode’s work order. Rejections, duplicates, incorrect fields, and submission rewards do not establish exclusion. A failed outcome alone does not identify the mistake. If a failed draft contains only distinct, confirmed-correct required sections, at least one required section is missing, but the failure does not say which. Compare both section IDs and field values when attempts share a work order.

The retrieved evidence supports the following policy and field mapping for the matching catalog. Check the mapping against the current catalog and reconsider the policy if current evidence conflicts with it.

- `a` — always required; `position`, `start_date`.
- `b` — always required; `contact_name`, `contact_email`.
- `c` — required if `cohort_training` is true; `training_session`, `training_date`.
- `d` — required if `company_equipment` is true; `handover_method`, `handover_date`.
- `e` — required only if both `cross_city_move` and `support_requested` are true; `relocation_contact`, `relocation_deadline`.
- `f` — required if `normally_remote` is true; `access_slot`.
- `x` and `y` — never required; their reference fields are `referral_code` and `benefit_name`, respectively.

## Execution Checklist
1. Read the five named flags, catalog, current reference strings, draft, and remaining call budget. For a profile with all five flags true, the matching policy requires `a`, `b`, `c`, `d`, `e`, and `f`, but not `x` or `y`.
2. Build the entire plan before changing the draft. For each required section, match exactly the current catalog’s field names and copy the current work order’s strings verbatim. Preserve punctuation, spacing, date formats, and time zones, especially in `access_slot`.
3. Check that the episode is open and the remaining budget covers one append per missing section plus one call for submission. The episode starts with 12 calls; the six-section plan needs seven calls from an empty draft.
4. After each attempt, check `ok`, the returned `draft`, `status`, and `calls_left`. On rejection, read `error` and confirm the draft did not change. Retry only after correcting the cause and confirming the episode is still open and the remaining plan still fits.
5. Before submission, audit the entire draft for exactly one copy of each required section, no extras, exact field keys, and exact current reference strings. Order does not matter. After submission, verify that the status is `submitted`; acceptance does not reveal the hidden grade.

## Cautions
Reference values exist for excluded sections, so their presence is not evidence of eligibility. Live rewards are hidden, and an accepted append does not prove that the section or its values are correct. There is no edit or removal operation: a second copy cannot repair a bad first copy. Resolve policy and field uncertainty before changing the draft rather than probing with speculative appends.

Current observations and environment feedback always override this skill.