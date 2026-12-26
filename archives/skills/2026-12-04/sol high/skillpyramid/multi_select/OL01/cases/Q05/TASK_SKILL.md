# Infer Onboarding Letter Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Infer the company's inclusion policy one section at a time, then verify that the append-only letter contains exactly the required sections and their verbatim current work-order values.

## Possible Strategies
1. Read the current catalog, reference values, and five flags: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`. Keep section eligibility separate from field accuracy.
2. Build historical inclusion and exclusion labels per section. A successful final draft establishes the exact required set for its profile, including exclusion of omitted catalog sections. A reward of 1 confirms inclusion. A reward of 0 confirms exclusion only when the call was accepted, appended the first copy of that section in the episode, and used exactly the catalog fields and reference strings for that historical work order. Otherwise, the zero does not label eligibility. An unwritten section in a failed episode is also unlabeled.
3. For each section, consider both constants and every Boolean truth table over one or two flags, including negations and non-monotone rules. Eliminate rules that contradict confirmed labels. If all survivors agree on the current profile, use that decision even if their full rules differ. If they disagree, seek stronger evidence rather than guessing; if none survive, recheck the flags and evidence labels.

## Retrieved Lessons
The verified historical evidence summarized in *infer-and-draft-onboarding-sections* supports the following policy and field mappings. Check them against the current company policy context and catalog before relying on them.

- `a` — always required; `position`, `start_date`.
- `b` — always required; `contact_name`, `contact_email`.
- `c` — required if `cohort_training` is true; `training_session`, `training_date`.
- `d` — required if `company_equipment` is true; `handover_method`, `handover_date`.
- `e` — required only if both `cross_city_move` and `support_requested` are true; `relocation_contact`, `relocation_deadline`.
- `f` — required if `normally_remote` is true; `access_slot`.
- `x` and `y` — never required under this policy, even when `referral_code` and `benefit_name` are populated.

Under this policy, a profile with only cohort training and normally remote work set to true requires `a`, `b`, `c`, and `f`. Historical strings never carry forward: for example, a zero caused by an incorrect `access_slot` does not rule out `f`, and the correct slot must come from the current work order.

## Execution Checklist
1. Plan the entire letter before making irreversible changes. Resolve eligibility for each catalog ID and pair each required section with exactly its catalog field names and the current reference strings. Preserve spelling, whitespace, punctuation, dates, and time-zone text.
2. Confirm the draft is open and `calls_left` covers every remaining required first append plus one call for submission. The episode begins with 12 calls; rejected calls count against that budget.
3. After each attempt, inspect `ok`, `draft`, `status`, and `calls_left`. A rejection leaves the draft unchanged: use the error to correct the issue, and retry only if the draft is still open and the remaining calls can cover the plan. An accepted append should add exactly the intended entry; do not repeat an accepted section.
4. Before submission, compare the entire draft with the plan: exactly one copy of every required ID, no extras, exactly the permitted field keys, and verbatim current values. Order does not matter. After submission, check for `status: submitted`; it confirms submission, not the hidden grade.

## Cautions
- A failed letter does not identify a bad section. For repeated attempts on the same work order, compare the section IDs and every field value. Keep first-copy tracking separate for each episode.
- Populated reference fields do not establish eligibility. Live rewards are hidden, and acceptance does not validate either inclusion or field correctness. Do not probe the policy with live additions.
- An accepted wrong copy cannot be edited or removed. Adding a correct copy creates a duplicate rather than repairing it. Do not assume a completion path once an irreversible mismatch appears.

Current observations and environment feedback always override this skill.