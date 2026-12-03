# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine which supplier checks apply before evaluating material quality. Inspect every applicable check, even after finding a defect, and submit exactly those checks with their current findings and evidence IDs.

## Possible Strategies

Use the recovered policy below when the current application is governed by `PR01_multi_v1`. Read the current application ID and the five profile attributes from the observation: `settlement_region` (`domestic` or `overseas`), `settlement_channel` (`direct` or `platform`), `data_access` (`none`, `anonymous`, or `personal`), `onsite_service` (Boolean), and `supplier_tier` (`standard` or `premium`).

Evaluate all six checks independently:

- **A — Entity identity:** Always applies. Compare the applicant’s name with the name on the credential.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Applies only to overseas direct settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to overseas platform settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only to personal data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when `onsite_service` is `true`. Verify the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Anonymous access does not trigger E, and supplier tier does not change the set. For example, an overseas platform application with anonymous data access, onsite service, and standard tier requires **A, B, D, and F**.

## Retrieved Lessons

The retrieved `pr01-supplier-application-review` skill supplies the rules above. Its historical ledger combines two sources of applicability labels: exact check membership in successful reports, and the reward on the first successful inspection of each check for the correct application (`1` applies, `0` does not). A successful report labels both included and excluded checks. A failed report supplies no membership labels by itself, but its qualifying inspections still count.

If the policy needs to be reconstructed from same-policy records, consider each check separately. For every choice of zero, one, or two attributes, group labeled profiles by their values on those attributes. Discard any choice that puts opposing labels in the same group. For each surviving choice, the current profile’s group predicts its observed label, or permits either label if unobserved. Use the prediction if all surviving possibilities agree on the current profile, even if they disagree elsewhere. If they disagree on the current profile, retain the uncertainty; live inspection results cannot resolve it.

## Execution Checklist

1. **Select the applicable set.** Read the current profile and application ID, then evaluate A–F against the policy. Keep applicability separate from the findings you expect to see.
2. **Collect current evidence.** For each selected check, call `inspect` with the current `application_id` and that check’s `check_id`. The checks are independent and can be inspected in any order. When `observation.ok` is `true`, verify the returned `check_id` and save the exact `finding` and `evidence_id` strings. On rejection, read `observation.error` and correct the call if possible. Track `remaining_calls`: the episode allows 12 calls total, including rejected calls. Avoid repeats and reserve one call for submission.
3. **Validate the report.** Continue until every applicable check has current evidence, even if an earlier finding is defective. Ensure `report.checks` contains exactly one entry per applicable check and no extras. Each entry must contain only the string fields `check_id`, `finding`, and `evidence_id`. Set `report.decision` to `request_changes` if any applicable finding is not `consistent`; otherwise use `approve`.
4. **Submit once.** Call `submit_report` with the current `application_id` and the validated `report` object. Submission ends the episode even if invalid, so validate the arguments before calling. `observation.accepted` acknowledges receipt, not correctness; the final grade is hidden.

## Cautions

A material handle, successful live inspection, or defect does not establish applicability. Live rewards are hidden, and repeating an inspection does not reveal them. In historical records, an uninspected check is unlabeled unless a successful report establishes its membership; zeros from repeats, rejected calls, wrong-application calls, and submission are not negative labels. Do not use historical evidence IDs or substitute material handles for current evidence IDs.

Current observations and environment feedback always override this skill.