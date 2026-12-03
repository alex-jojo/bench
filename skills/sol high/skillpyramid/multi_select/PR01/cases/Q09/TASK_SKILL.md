# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine which checks apply from the supplier’s profile, collect current evidence for each applicable check, and submit only those checks. Applicability and material quality are separate: a defect changes the decision, not the required check set.

## Possible Strategies

Read the current `application_id` and all five profile attributes from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Use the full observation when the task summary omits an attribute. Apply the fixed policy before inspecting materials.

## Retrieved Lessons

The retrieved `pr01-supplier-application-review` skill gives these applicability rules:

- **A — Entity identity:** Always required. Compare the applicant’s name with the name on the credential.
- **B — Account ownership:** Always required. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Required only for `overseas` and `direct` settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Required only for `overseas` and `platform` settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Required only for `personal` data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Required only when `onsite_service` is `true`. Verify the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Anonymous access does not trigger E. Supplier tier does not affect the check set. For example, a domestic, platform, personal-data, offsite, standard profile requires exactly **A, B, and E**.

If the policy needs to be reconstructed, use successful historical reports as exact sets, labeling included checks applicable and excluded checks inapplicable. Also use reward `1` or `0` from the first successful inspection of each check for the correct application, including in failed episodes. For each check independently, consider truth tables over zero, one, or two profile attributes. Reject a choice of attributes if historical rows with the same values for those attributes have conflicting labels. Leave unlabeled cells unconstrained. Use a prediction when all compatible rules agree on the current profile; otherwise revisit the evidence and treat any remaining disagreement as unresolved.

## Execution Checklist

1. Determine the applicable set for the current profile. Use the application ID, not the supplier name or a material handle.
2. For each applicable check, call `inspect` with the current `application_id` and the letter as `check_id`. On `observation.ok=true`, save `observation.check_id`, `observation.finding`, and `observation.evidence_id` exactly as returned. Checks are independent and may be inspected in any order. Continue after any defect.
3. On rejection, read `observation.error` and correct the call if possible. Track `remaining_calls`: all calls count toward the 12-call limit, and one must remain for submission. Do not repeat a successful inspection.
4. Before submitting, verify that the selected set, successful current inspections, and report entries match. Each entry must contain exactly the string fields `check_id`, `finding`, and `evidence_id`. Use `request_changes` if any applicable finding is defective; otherwise use `approve` when all applicable findings are `consistent`.
5. Call `submit_report` with the current `application_id` and a `report` object containing the `checks` array and `decision`. Include every applicable check exactly once and no other checks.

## Cautions

Live inspections return material results, not applicability labels. Do not infer applicability from check names, material handles, or findings. A failed historical report alone does not identify a mistaken check. An uninspected check has no inspection label, and zeros from repeats, invalid calls, wrong-application calls, or submission are not negative labels. Never reuse historical findings or evidence IDs. Submission ends the episode even if invalid; `observation.accepted` confirms receipt, not correctness.

Current observations and environment feedback always override this skill.