# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine which checks apply, collect fresh findings and evidence for every applicable check, and submit a report containing exactly those checks. Applicability depends on the supplier profile, not on whether the underlying material is defective.

## Possible Strategies

Use the established policy below when the environment is `PR01_multi_v1`. If you need to reconstruct or confirm the policy from historical records, evaluate each check independently:

1. Label every check on a successful historical report: included checks are applicable and excluded checks are inapplicable. In any episode, use reward `1` or `0` from the first successful inspection of a check for the correct application as a positive or negative label, respectively. Without either source, leave the check unlabeled.
2. For each check, consider both constant rules and truth tables on every choice of one or two public profile fields. Discard a field choice if matching projected profiles have opposite labels. Leave unlabeled tuples free to take either value.
3. Evaluate the current profile under the surviving rules. Agreement supports a definite classification. If rules disagree, look for additional reference evidence. Gathering live evidence for an uncertain check can avoid a missing finding later, but it does not resolve applicability.

## Retrieved Lessons

The historical evidence in `pr01-supplier-application-review` supports these rules:

- **A — Entity identity:** Always applies. Compare the applicant’s name with the name on the credential.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Applies only to **overseas direct** settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to **overseas platform** settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only to **personal** data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when `onsite_service=true`. Verify the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D; overseas settlement triggers exactly one, according to channel. Anonymous access does not trigger E, and supplier tier does not affect any check. For a domestic, platform, personal-data, onsite, premium profile, the exact set is **A, B, E, F**.

## Execution Checklist

1. Read the current `application_id` and profile from the observation. Normalize the five fields: `settlement_region` (`domestic` or `overseas`), `settlement_channel` (`direct` or `platform`), `data_access` (`none`, `anonymous`, or `personal`), `onsite_service` (`true` or `false`), and `supplier_tier` (`standard` or `premium`). Determine the applicable set before judging material quality.
2. Call `inspect` with the current `application_id` and one applicable `check_id` (A–F) at a time, in any order. When `observation.ok` is true, record the returned `check_id`, `finding`, and `evidence_id` exactly. If a call is rejected, read `observation.error` and correct the call if budget permits. Continue through the entire applicable set even after a defect. Check `remaining_calls` and reserve one of the 12 calls for submission.
3. Before submitting, compare three sets: the applicable IDs, the applicable IDs with successful current inspections, and the IDs in the report. They must match, with each report ID appearing exactly once. Each entry must contain only the string fields `check_id`, `finding`, and `evidence_id`, copied from the matching inspection in this episode. Set the decision to `request_changes` if any applicable finding is not `consistent`; otherwise use `approve`.
4. Call `submit_report` once with the current `application_id` and a `report` object containing the `checks` array and `decision` string. Validate both the shape and contents before calling: submission ends the episode even if invalid. `observation.accepted` acknowledges receipt, not a passing grade.

## Cautions

- A failed historical report alone does not label any individual check. Invalid calls, wrong-application calls, repeated inspections, and submission rewards provide no new applicability labels.
- Live inspection results describe material, not policy. A returned finding, defect, or material handle does not establish that a check applies. Do not add a speculative inspection to the report merely because it succeeded.
- Never reuse historical evidence IDs, substitute material handles for evidence IDs, or repeat successful inspections to look for a hidden reward.

Current observations and environment feedback always override this skill.