# Infer Onboarding Section Requirements

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare an append-only onboarding letter containing exactly one copy of each required section, no extras, and the exact catalog fields and current reference strings. Decide which sections apply before preparing their fields.

## Possible Strategies
Use a successful historical attempt with the same five flags, under the same fixed policy, to identify the required section set. Use the current work order, not the historical attempt, for field values.

Otherwise, infer each section independently. Consider both constant rules and every Boolean truth table over any one or two of the five flags. Discard rules that contradict reliable inclusion or exclusion evidence. A decision is resolved if all surviving rules agree on the current profile, even if they disagree elsewhere. If no rule survives, recheck the flags, field comparisons, and evidence labels. If rules disagree on the current profile, seek stronger evidence before making an irreversible addition.

## Retrieved Lessons
The historical evidence in *infer-and-draft-onboarding-sections* supports this policy and field mapping. Use it when the current task uses the same policy, and check the mapping against the current catalog:

- `a`: always required; `position`, `start_date`.
- `b`: always required; `contact_name`, `contact_email`.
- `c`: required when `cohort_training` is true; `training_session`, `training_date`.
- `d`: required when `company_equipment` is true; `handover_method`, `handover_date`.
- `e`: required only when both `cross_city_move` and `support_requested` are true; `relocation_contact`, `relocation_deadline`.
- `f`: required when `normally_remote` is true; `access_slot`.
- `x` and `y`: never required; their reference fields are `referral_code` and `benefit_name`, respectively.

Under this policy, a profile with only `support_requested` true requires `a` and `b`. Relocation reference values do not make `e` applicable without a cross-city move.

When using historical attempts, assign labels as follows:
- A successful final draft gives the exact required set: included sections are required and omitted catalog sections are excluded.
- A reward of 1 confirms inclusion and correct fields on the first appended copy. A reward of 0 confirms exclusion only if the entry was accepted, was the first appended copy of that section in that episode, and exactly matched the catalog fields and that episode’s reference strings.
- Rejections, duplicates, wrong-value entries, submission rewards, and omissions from failed attempts do not label an individual section. If a failed final draft contains only distinct, confirmed-correct required entries, at least one required section was missing, but failure does not identify which. Compare both IDs and strings when reconciling attempts for the same work order.

## Execution Checklist
1. Read all five current flags, the section catalog, the reference strings, and any supplied history. Resolve inclusion for every catalog section before changing the draft.
2. Prepare the complete intended draft. For each required ID, use exactly the catalog keys and copy the current strings verbatim, including punctuation, whitespace, and any time-zone text.
3. Compare the intended draft with the observed draft. Confirm that the remaining required additions plus one submission fit within `calls_left`. The episode permits 12 calls in total, including rejections.
4. After any attempted addition, inspect `ok`, `draft`, `status`, and `calls_left`. On rejection, read `error` and verify the draft is unchanged. Consider a corrected retry only if the status is open and enough calls remain for all outstanding additions and submission. On acceptance, verify the appended ID and fields against the plan before proceeding.
5. Before submission, verify that the open draft has exactly one copy of every required section, no extras, and exact keys and values. Order does not matter. Afterward, check for `submitted` status; it confirms submission, not the hidden grade.

## Cautions
Do not add sections to test whether they apply: live rewards are hidden, and `ok: true` only confirms acceptance. An accepted wrong or extra entry cannot be removed, and a correct second copy does not repair a wrong first copy. If evidence is missing or conflicts with the retrieved policy, preserve the uncertainty rather than guessing. No concrete operations are specified here because the current action space is empty.

Current observations and environment feedback always override this skill.