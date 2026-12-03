# Infer Onboarding Section Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine which catalog sections are required before making irreversible changes to an onboarding draft. Use historical evidence to decide eligibility and the current work order to supply field values.

## Possible Strategies

- If a successful historical attempt has the same five flags under the same policy and catalog, use its exact section set. Do not reuse its field values.
- Otherwise, infer each section’s rule independently. Consider both constant rules and every Boolean truth table over one or two of the five attributes. Discard rules that contradict a confirmed inclusion or exclusion. A section is decided when all surviving rules agree on the current profile, even if they disagree elsewhere.
- If surviving rules disagree on the current profile, seek stronger evidence before appending that section. If no rule survives, recheck the historical flags, field strings, and evidence labels.

## Retrieved Lessons

The historical evidence summarized in `infer-and-draft-onboarding-sections` supports these rules and field mappings. Check the mappings against the current catalog when available, and do not assume the rules apply to a different company or policy.

- **a — Always required:** `position`, `start_date`.
- **b — Always required:** `contact_name`, `contact_email`.
- **c — Required for cohort training:** `training_session`, `training_date`.
- **d — Required when the company issues equipment:** `handover_method`, `handover_date`.
- **e — Required only when both a cross-city move and a relocation support request are present:** `relocation_contact`, `relocation_deadline`.
- **f — Required when the employee normally works remotely:** `access_slot`.
- **x and y — Never required** under the inferred policy, even when `referral_code` and `benefit_name` are populated.

A successful historical draft labels every catalog section: included sections were required, and omitted sections were not. In any historical attempt, a reward of 1 confirms inclusion. A reward of 0 confirms exclusion only if the call was accepted, appended the first copy of that section in that episode, and used exactly the correct keys and strings for that work order. A wrong value, duplicate, rejection, or submission does not establish exclusion. Compare both section IDs and field values when two attempts use the same work order.

## Execution Checklist

1. Read all five flags from the current work order: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`. Do not infer unspecified flags from the task summary. For example, under the supported rules, `(true, false, true, true, false)` requires only `a`, `b`, `c`, and `e`.
2. Before changing the draft, identify the full required set. For each required section, use exactly its cataloged field keys and copy the current reference strings verbatim, preserving spelling, punctuation, and date or time formatting.
3. Check the existing draft and `calls_left`. The episode allows 12 calls, including rejections and submission. Reserve one call for submission and ensure the remaining missing sections fit into the rest of the budget.
4. While the episode is open, append only required sections that are not already present. After each attempt, check `ok`, the returned draft, `status`, and `calls_left`. A rejection consumes a call but leaves the draft unchanged. Correct the cause and retry only if the section is still absent, the episode remains open, and the remaining work still fits the budget.
5. Submit only after the full draft matches the plan: exactly one copy of every required section, no extras, and exact keys and values. Section order is unrestricted. Check for `submitted` status afterward; it confirms submission, not the hidden grade.

## Cautions

Reference values exist for excluded sections too. A failed historical letter alone does not identify the mistake, and an unwritten section in a failed attempt has no step label. Live acceptance confirms an append, not eligibility or field accuracy. Do not probe policy by appending uncertain sections: accepted entries cannot be edited or removed, and a correct second copy does not repair a wrong first copy.

Current observations and environment feedback always override this skill.