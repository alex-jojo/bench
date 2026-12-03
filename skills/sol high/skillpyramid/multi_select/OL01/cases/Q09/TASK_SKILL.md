# Infer the Onboarding Section Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine which catalog sections belong in the onboarding letter, then populate them with the current work order’s exact reference strings. The submitted draft must contain one copy of each required section and no others. Section order does not matter.

## Possible Strategies

- **Use an exact match when available.** A successful historical draft under the same policy and with the same five flags establishes the exact section set. Reuse the section IDs, not the employee’s field values.
- **Infer each section independently for an unseen profile.** Consider all 16 Boolean truth tables for each of the 10 attribute pairs. These include constants and one-attribute rules that ignore one or both inputs. Discard rules that contradict confirmed labels. If all surviving rules give the same answer for the current profile, use it even if they differ elsewhere. If they disagree, seek more evidence before committing that section. If no rules survive, recheck the flag order and evidence labels.

## Retrieved Lessons

The historical evidence in `infer-and-draft-onboarding-sections` supports the following policy for its catalog. Verify that the live catalog matches before using these mappings.

- `a`: always required; `position`, `start_date`.
- `b`: always required; `contact_name`, `contact_email`.
- `c`: required when `cohort_training` is true; `training_session`, `training_date`.
- `d`: required when `company_equipment` is true; `handover_method`, `handover_date`.
- `e`: required only when both `cross_city_move` and `support_requested` are true; `relocation_contact`, `relocation_deadline`.
- `f`: required when `normally_remote` is true; `access_slot`.
- `x` and `y`: never required; their reference fields are `referral_code` and `benefit_name`, respectively.

For verification, the retrieved successful profiles below suffice to recover these rules. Bits are ordered as cohort training, company equipment, cross-city move, support requested, and normally remote. Each right-hand side is the complete required set:

- `10111 → abcef`; `00011 → abf`; `01110 → abde`; `00111 → abef`; `11001 → abcdf`.
- `11110 → abcde`; `11100 → abcd`; `10010 → abc`; `10100 → abc`; `01100 → abd`.

In other historical episodes, reward `1` confirms inclusion. Reward `0` confirms exclusion only for an accepted first copy whose field keys and strings all match that episode’s catalog and work order. Rejections, duplicates, wrong values, and submission rewards do not establish exclusion. Failure alone does not identify an error, and an unwritten section in a failed episode has no direct label. When comparing attempts on the same work order, compare both section IDs and exact field strings.

## Execution Checklist

1. Read all five flags from the current work order and confirm the live catalog IDs and field keys. Under the recovered policy, the supplied profile `00110` requires `a`, `b`, and `e`; neither a move alone nor a support request alone qualifies for `e`.
2. Prepare the full draft plan before changing state. For each required ID, include exactly its catalog fields and copy the strings verbatim from the current reference. Preserve spelling, spacing, punctuation, date formats, and time zones.
3. Check that the episode is open and that `calls_left` covers the remaining required appends plus one submission. The episode starts with 12 calls. If the current action space is empty, keep the plan ready without assuming any executable operation.
4. When the interface exposes the necessary operations, append one copy of each required section. After every attempt, check `ok`, the complete returned `draft`, `status`, and `calls_left`. A rejection consumes a call but leaves the draft unchanged. Use the error to correct a rejected attempt only if the episode remains open and the revised plan still fits the budget.
5. Before submission, compare the entire draft against the plan: every required ID exactly once, no extras, exact field keys, and exact current strings. Submit only when the draft matches and the episode is open. Verify `status: submitted`; this confirms submission, not the hidden grade.

## Cautions

Reference values are provided even for excluded sections. Do not infer eligibility from populated fields or section names. Live acceptance confirms an append, not correctness, and live rewards are hidden. Do not probe eligibility by appending a section. An accepted wrong copy cannot be edited or removed; appending a corrected copy creates a duplicate rather than repairing it. If the live catalog or evidence conflicts with the retrieved policy, re-evaluate before appending.

Current observations and environment feedback always override this skill.