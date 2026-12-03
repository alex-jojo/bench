# Infer and Draft Onboarding Sections

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine which catalog sections belong in an onboarding letter, independently of what values belong in their fields. Prepare a draft containing exactly one copy of every required section, no extras, and the current work order’s verbatim strings.

## Possible Strategies

Read all five Boolean flags from the current work order: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`. Use the full profile, not just the attributes mentioned in the task instruction. Identify candidate sections from the current catalog, not from the presence of reference values.

A successful historical letter for the same profile under the same policy establishes the exact required section set. Otherwise, evaluate each section independently: consider both constant rules and all Boolean truth tables over one or two flags. Discard any rule that conflicts with a confirmed inclusion or exclusion. If every surviving rule gives the same result for the current profile, use that result even if the rules disagree elsewhere. If they disagree on the current profile, look for stronger evidence before making an irreversible write. If no rules survive, recheck the flag order, episode boundaries, field comparisons, and evidence labels.

## Retrieved Lessons

The historical evidence summarized in *infer-and-draft-onboarding-sections* distinguishes section eligibility from field accuracy:

- A successful final draft confirms inclusion of every section present and exclusion of every catalog section omitted. Do not reuse its field values for a different work order.
- A historical reward of `1` confirms that the section was required and its first appended copy was correct. A reward of `0` confirms exclusion only if the call successfully appended the first copy and its entire field object matches that episode’s catalog and reference. Wrong values, duplicates, rejected calls, and submission rewards do not establish exclusion.
- Failure alone does not diagnose an error, and an unwritten section in a failed episode has no step label. When comparing attempts for the same work order, compare the field keys and strings as well as the section IDs.

The retrieved history supports the following policy and field mapping for its catalog. Use this as a shortcut only when it applies to the same fixed company policy and the current catalog confirms the mapping.

- `a`: always required; `position`, `start_date`.
- `b`: always required; `contact_name`, `contact_email`.
- `c`: required when `cohort_training` is true; `training_session`, `training_date`.
- `d`: required when `company_equipment` is true; `handover_method`, `handover_date`.
- `e`: required when both `cross_city_move` and `support_requested` are true; `relocation_contact`, `relocation_deadline`.
- `f`: required when `normally_remote` is true; `access_slot`.
- `x` and `y`: never required under this policy, even if `referral_code` and `benefit_name` appear in the reference.

If the snapshot applies, Q06 has only `normally_remote` true, so the predicted set is `a`, `b`, and `f`. Confirm against the current catalog before acting.

## Execution Checklist

1. Resolve eligibility for every current catalog section. For each required section, build the complete field object using exactly the catalog keys and the current reference strings. Preserve spelling, spacing, dates, and time zones.
2. Compare the plan with the observed draft and `calls_left`. The episode allows 12 calls total, including rejections and submission. Reserve one call for submission and ensure the remaining allowance covers every missing section. If no current action space is supplied, keep the plan unexecuted until permitted actions are available.
3. While the draft is open, append each missing required section once. After each attempt, check `ok`, the full returned `draft`, `status`, and `calls_left`. A rejection leaves the draft unchanged but consumes a call. Use `error` to correct the arguments, and retry only if the draft is still open and the remaining budget covers all outstanding work and submission.
4. Before submission, audit the complete draft against the plan: one copy of every required ID, no extras, exact field keys, and verbatim current values. Section order does not matter. Submit only after that audit passes. Confirm that the returned status is `submitted`; this does not reveal the hidden grade.

## Cautions

Reference values are supplied for excluded sections too. Live rewards are hidden, and `ok: true` means only that the append was accepted, not that it was correct or needed. Do not probe eligibility with trial writes. An accepted copy cannot be edited or removed; adding a correct copy after a wrong one creates a duplicate rather than repairing it. Only an open draft permits another action.

Current observations and environment feedback always override this skill.