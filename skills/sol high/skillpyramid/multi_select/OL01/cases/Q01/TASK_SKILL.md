# Infer Onboarding Letter Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine which sections the current employee needs, then assemble an append-only letter containing exactly one correct copy of each required section.

## Possible Strategies

Separate section selection from field validation. Use the employee’s flags to decide what belongs; use the catalog and current work order to decide what to put in it. A successful historical letter for the same flag profile establishes the exact section set under the same policy, but its field values are not a source for the current letter.

When no successful profile matches, evaluate each section independently. Consider always and never, plus every Boolean truth table over one or two of the five flags, including negations and mixed conditions. Discard any rule that contradicts a reliable label. A section’s decision is resolved if all surviving rules agree on the current profile, even if they disagree elsewhere. If they disagree on the current profile, seek stronger evidence before making an irreversible append. If no rule survives, recheck the profiles and labels.

## Retrieved Lessons

- A successful final draft labels every catalog section: included sections are required and omitted ones are not. A historical reward of 1 confirms that a section was required and its first appended copy was correct.
- A historical reward of 0 establishes exclusion only for an accepted first copy with exactly the right keys and values. Rejected calls, duplicates, wrong values, and submission rewards do not label inclusion. Omission from a failed letter is not a negative label. If a failed submitted letter contains only distinct, confirmed-correct required sections, at least one required section was missing, but the failure does not identify it.
- When attempts share a work order, compare field strings as well as section IDs. The right section set can still fail because of one wrong value.
- The historical evidence summarized in *infer-and-draft-onboarding-sections* resolves the OL01 policy as follows, subject to the current catalog and any newer evidence:
  - Always include `a` (`position`, `start_date`) and `b` (`contact_name`, `contact_email`).
  - Include `c` (`training_session`, `training_date`) only when `cohort_training` is true, and `d` (`handover_method`, `handover_date`) only when `company_equipment` is true.
  - Include `e` (`relocation_contact`, `relocation_deadline`) only when both `cross_city_move` and `support_requested` are true.
  - Include `f` (`access_slot`) only when `normally_remote` is true. Never include `x` or `y`.

## Execution Checklist

1. Read the current company, flag values, reference strings, and draft. Check section IDs and field keys against the current catalog when available. For the observed OL01 profile with all five flags false, the retrieved policy selects only `a` and `b`; all other reference values are irrelevant to this letter.
2. Prepare the entire target before changing the draft. For each required section, use exactly its catalog keys and copy the current work order’s strings verbatim. Compare the target with the existing draft and identify which required entries are still absent.
3. Check that the episode permits further actions and that the remaining budget covers every missing entry plus one call for submission. The episode starts with 12 calls; rejections count against that limit.
4. As each entry is appended through an available action, verify acceptance, the returned draft, status, and remaining count. If rejected, use the error to correct the arguments and retry only if the draft is still open and the budget permits. Rejection leaves the draft unchanged.
5. Before submission, compare the complete draft with the target: exactly one entry per required ID, no extras, the exact field keys, and verbatim strings. Section order does not matter. Verify that the returned status is submitted; this does not reveal the grade.

## Cautions

Do not infer inclusion from the presence of reference values. Do not probe with speculative entries: live rewards are hidden, and acceptance does not establish correctness. An accepted entry cannot be edited or removed; appending a correct copy after a wrong one creates a duplicate rather than repairing it. Do not apply the OL01 rules to another company without evidence that the policy is shared.

Current observations and environment feedback always override this skill.