# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose

Determine applicability from the supplier’s profile before inspecting materials. Collect current-episode evidence for every applicable check, then submit exactly those checks and a decision based on their findings.

## Possible Strategies

Use the historical policy below when the application is governed by `PR01_multi_v1`. Read all five attributes from the current application: `settlement_region` (`domestic` or `overseas`), `settlement_channel` (`direct` or `platform`), `data_access` (`none`, `anonymous`, or `personal`), `onsite_service` (`true` or `false`), and `supplier_tier` (`standard` or `premium`). Use the structured observation for attributes omitted from the task summary.

If the policy needs to be reconstructed, evaluate each check independently. For every choice of zero, one, or two attributes, group historical labels by their values on those attributes. Discard a choice if any group contains conflicting labels. For each remaining choice, an unlabeled group can be either applicable or inapplicable. Applicability on the current profile is established when all compatible policies agree there, even if they disagree elsewhere. If they disagree, seek more reliable historical labels or policy references; live inspection cannot resolve the disagreement.

## Retrieved Lessons

The historical evidence in `pr01-supplier-application-review` supports these rules:

- **A — Entity identity:** Always applies. Compare the applicant’s name with the credential name.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Applies only to overseas direct settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to overseas platform settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only to personal data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when staff will work onsite. Verify their employer and credential validity.

Domestic settlement triggers neither C nor D. Anonymous access does not trigger E, and supplier tier does not change the applicable set. For the supplied domestic, platform, no-data, offsite, standard profile, only A and B apply; their findings are not yet known.

When deriving labels from history, a successful report gives the exact applicable set, so its omissions are negative labels. In any episode, the first valid inspection of a check for the correct application gives a positive label at reward `1` or a negative label at reward `0`. A failed report alone does not identify a mistaken check, but valid first inspections in that episode still provide labels.

## Execution Checklist

1. Read the current `application_id` and profile, then evaluate A–F independently to form the applicable set.
2. For each applicable check, call `inspect` with the current `application_id` and the letter as `check_id`, not the material handle. On `observation.ok=true`, verify the returned `check_id` and record its `finding` and `evidence_id` verbatim. On rejection, read `observation.error` and correct the call if possible. Track `remaining_calls`: all calls count toward the 12-call budget, including rejected ones. Reserve one call for submission and continue through the full applicable set even after a defect.
3. Before submitting, reconcile the applicable set, successful current inspections, and report entries. Each applicable check must appear exactly once, with its matching current-episode `finding` and `evidence_id`. Exclude all inapplicable checks. Set `decision` to `request_changes` if any applicable finding is defective; otherwise use `approve`.
4. Call `submit_report` with the current `application_id` and a `report` containing `checks` and `decision`. Each entry in `checks` contains only the string fields `check_id`, `finding`, and `evidence_id`. Validate the payload before calling: submission ends the episode even if invalid, and `observation.accepted` acknowledges receipt, not correctness.

## Cautions

A live inspection describes material quality, not applicability. A defective material may be required, and a consistent material may be irrelevant. Do not infer policy from check names, material handles, or live findings. Historical zeros from repeat inspections, invalid calls, wrong-application calls, or submissions are not negative labels. A check omitted from an unsuccessful report has no label unless a valid historical inspection supplies one. Avoid repeat inspections and never reuse historical findings or evidence IDs.

Current observations and environment feedback always override this skill.