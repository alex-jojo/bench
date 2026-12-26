# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks apply before evaluating material quality. Inspect every applicable check and submit exactly those checks with findings and evidence IDs from the current episode.

## Possible Strategies
Use the policy reconstructed in `pr01-supplier-application-review`. Evaluate each check independently:

- **A — Entity identity:** Always applies. Compare the applicant’s name with the credential name.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Applies only to **overseas, direct** settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to **overseas, platform** settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only to **personal** data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when `onsite_service` is `true`. Verify the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Anonymous access does not trigger E, and supplier tier does not affect applicability. For the supplied domestic, direct, personal, onsite, standard profile, the expected set is **A, B, E, F**. Recompute from the live profile rather than reusing that set.

## Retrieved Lessons
The retrieved skill provides both the fixed rules and the evidence method behind them. To verify or reconstruct policy, use a successful historical report as the exact applicable set for its profile. In any historical episode, the first successful inspection of a check for that episode’s application labels it applicable at reward `1` and inapplicable at reward `0`, even if its material was defective. A failed report alone gives no check-level labels.

For each check, consider constants and Boolean rules over every choice of one or two attributes. Eliminate attribute choices for which the same projected values have conflicting trusted labels. For each surviving choice, look up the current profile’s projected values; an unlabeled combination permits either answer. Treat the result as established only if all compatible rules agree. If trusted evidence conflicts or no rule survives, audit the source labels before drawing a conclusion.

## Execution Checklist
1. Read the current `application_id` and profile. Normalize region to `domestic` or `overseas`, channel to `direct` or `platform`, data access to `none`, `anonymous`, or `personal`, onsite service to Boolean `true` or `false`, and tier to `standard` or `premium`. Derive the applicable set before building the report.
2. Call `inspect(application_id, check_id)` for each applicable check in any order. Pass the current application ID and the letter `A`–`F`, not the material handle. On `observation.ok=true`, save the exact returned `check_id`, `finding`, and `evidence_id`. Continue through the entire applicable set even after a defect.
3. Track top-level `remaining_calls` and `done`. The episode allows 12 calls, including rejections and submission. On rejection, read `observation.error` and correct the call if possible; do not repeat successful inspections. Keep at least one call for submission.
4. Before calling `submit_report(application_id, report)`, verify that `report.checks` contains one object per applicable check, with exactly the string fields `check_id`, `finding`, and `evidence_id` copied from the corresponding current inspection. Exclude inapplicable checks and duplicates. Set `report.decision` to `request_changes` if any applicable finding is defective; otherwise set it to `approve` when all applicable findings are `consistent`.
5. Submit the validated payload once. Submission ends the episode even if the payload is invalid. `observation.accepted` acknowledges receipt, not correctness.

## Cautions
Live inspection results describe material quality, not applicability. A material handle, an available inspection, and a defect are not policy signals. Do not treat an uninspected check as negative unless a successful historical report excludes it. Repeated, rejected, wrong-application, and submission calls provide no applicability labels. Never reuse a historical finding or evidence ID in the current report.

Current observations and environment feedback always override this skill.