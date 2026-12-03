# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application under the fixed PR01_multi_v1 policy. Determine applicability before evaluating material quality, then inspect and report every applicable check, even after finding a defect.

## Possible Strategies
Read the current `application_id` and all five profile attributes: `settlement_region` (`domestic` or `overseas`), `settlement_channel` (`direct` or `platform`), `data_access` (`none`, `anonymous`, or `personal`), `onsite_service` (`true` or `false`), and `supplier_tier` (`standard` or `premium`). Use the full observed profile when the task summary omits an attribute.

Evaluate each check independently using the policy below. For the supplied overseas, platform, personal, off-site, premium profile, the applicable set is **A, B, D, E**. Recompute the set for each new application; the decision depends on the findings, not the profile alone.

## Retrieved Lessons
The historical labels in `pr01-supplier-application-review` identify these rules:

- **A — Entity identity:** Always applies. Compare the applicant's name with the name on the credential.
- **B — Account ownership:** Always applies. Compare the account owner's entity ID with the applicant's.
- **C — Direct settlement documents:** Applies only to overseas direct payments. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to overseas platform payments. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only to personal data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when `onsite_service=true`. Check the staff member's employer and credential validity.

Domestic settlement triggers neither C nor D. Neither anonymous access nor no access triggers E. Supplier tier does not change applicability.

If reconstructing the policy from history, label both included and excluded checks from successful reports. In any historical episode, use reward `1` as applicable and reward `0` as inapplicable only on the first successful inspection of that check for the correct application. A failed report alone gives no check-level label. For each check, consider all Boolean truth tables over zero, one, or two profile attributes and discard those that contradict valid labels. If surviving tables agree on the current profile, use that label even if the full rule is not unique. If they disagree, applicability remains unresolved; if none survive, recheck the label extraction and policy scope.

## Execution Checklist
1. Determine the applicable subset of A–F and reserve one of the 12 calls for submission.
2. Call `inspect(application_id, check_id)` for each applicable check, using the current application ID and the check letter, not its material handle. Checks can be inspected in any order. When `observation.ok=true`, save the returned `check_id`, `finding`, and `evidence_id` exactly. On rejection, read `observation.error` and check `remaining_calls` before retrying. Continue through the whole applicable set after any defect.
3. Before submitting, verify that the applicable set, successful current inspections for that set, and report entries match. The `report.checks` array must contain exactly one object per applicable check, with the string fields `check_id`, `finding`, and `evidence_id`. Use `request_changes` if any applicable finding is not `consistent`; otherwise use `approve`.
4. Call `submit_report(application_id, report)` with the current ID and the validated report. Submission ends the episode even if invalid. `observation.accepted` acknowledges receipt, not correctness.

## Cautions
Live inspections return material findings, not applicability labels. A defect does not make a check applicable or inapplicable. Do not infer applicability from check names, material handles, or live findings, and do not repeat inspections to resolve policy uncertainty. Rejected and redundant calls consume budget. Never reuse evidence from another episode or add extra or duplicate report entries.

Current observations and environment feedback always override this skill.