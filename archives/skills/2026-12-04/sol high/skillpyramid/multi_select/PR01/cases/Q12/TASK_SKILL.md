# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine which checks apply before evaluating material quality. Inspect every applicable check, then submit exactly those checks with their findings and evidence IDs from the current episode.

## Possible Strategies

Read the current `application_id` and profile: `settlement_region` (`domestic` or `overseas`), `settlement_channel` (`direct` or `platform`), `data_access` (`none`, `anonymous`, or `personal`), `onsite_service` (`true` or `false`), and `supplier_tier` (`standard` or `premium`). Evaluate each check independently using the historically established PR01_multi_v1 rules:

- **A — Entity identity: always applies.** Compare the applicant’s name with the name on the credential.
- **B — Account ownership: always applies.** Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents: applies only to overseas direct settlement.** Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization: applies only to overseas platform settlement.** Check the authorizing entity and signature verification record.
- **E — Data processing terms: applies only to personal data access.** Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials: applies only when `onsite_service=true`.** Verify the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Anonymous or no data access does not trigger E. Supplier tier does not change the required set. For a domestic, platform, no-data, onsite, standard profile, the applicable set is **A, B, F**.

## Retrieved Lessons

The historical evidence in `pr01-supplier-application-review` supports the rules above across all 48 possible profiles. If a rule needs to be reconstructed or checked against new historical evidence:

- In a successful episode, the submitted set labels every check: included means applicable and excluded means inapplicable.
- In any historical episode, the first successful inspection of a check for that episode’s application labels it: reward `1` means applicable and reward `0` means inapplicable. An uninspected check is unlabeled unless a successful report establishes its status. A failed report alone does not identify a mistake.
- For each check, consider constants and Boolean rules on every choice of one or two attributes. Group the reliable labels by the values of the chosen attributes and discard a choice if one group contains opposite labels. An unlabeled combination can be either applicable or inapplicable. Classify the current profile only if all surviving rules agree on its label; disagreement means the check is unresolved, and no surviving rule means the evidence or policy assumptions conflict.

## Execution Checklist

1. Confirm the current application ID and all five profile values. Build the applicable set before making calls.
2. Call `inspect` with the current `application_id` and each applicable `check_id`. The checks are independent and can be inspected in any order. On `observation.ok=true`, verify that `observation.check_id` matches the requested check and save its exact `finding` and `evidence_id`. Continue through the full set even after a defect.
3. If an inspection is rejected, read `observation.error` and correct the cause before retrying. Check `remaining_calls` and reserve one call for submission. The 12-call budget includes rejected calls and submission.
4. Before submitting, verify that the required set, successful current inspections, and report entries match exactly. Call `submit_report` with the current `application_id` and a `report` object containing `checks` and `decision`. Each entry in `checks` must contain exactly the string fields `check_id`, `finding`, and `evidence_id` copied from this episode. Use `request_changes` if any applicable finding is defective; use `approve` only if all applicable findings are `consistent`.
5. Treat `observation.accepted` as acknowledgment of receipt, not proof of correctness. Submission ends the episode even if invalid, so validate the report before the call.

## Cautions

A check’s name, material handle, or live inspection result does not establish applicability. Live inspection rewards are hidden, and defective material can still belong to an applicable check. Historical zeros from repeats, rejected calls, wrong-application calls, or submission are not negative labels. Do not repeat successful inspections or reuse historical findings or evidence IDs. Omitted, extra, or duplicate entries invalidate the exact set.

Current observations and environment feedback always override this skill.