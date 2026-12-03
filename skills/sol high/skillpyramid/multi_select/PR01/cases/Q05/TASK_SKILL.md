# Determine Applicability and Review a Supplier Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks apply before evaluating material quality. Inspect every applicable check, then submit exactly those checks with their current findings and evidence IDs.

## Possible Strategies
For PR01_multi_v1, use the fixed policy below. If reliable new evidence conflicts with it, verify the environment, profile, and labels before reconsidering the rules. To reconstruct a rule, consider each check independently: enumerate constant, one-attribute, and two-attribute Boolean rules, retaining only those that match every reliable label. A current label is determined if all surviving rules agree on the current profile, even if they disagree elsewhere. If none survive, recheck the inputs; if they disagree on the current profile, mark the check unresolved rather than treating it as inapplicable.

## Retrieved Lessons
The historical ledger in `pr01-supplier-application-review` identifies these applicability rules:

- **A — Entity identity:** Always applies. Compare the applicant’s name with the name on the credential.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Applies only to **overseas + direct** settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to **overseas + platform** settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only to **personal** data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when `onsite_service` is `true`. Verify the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Neither anonymous access nor no access triggers E. Supplier tier does not affect applicability. For example, an overseas, direct, onsite supplier with no data access requires **A, B, C, and F**, whether standard or premium.

When reconstructing policy from history, a successful report labels its listed checks applicable and every omitted check inapplicable. Within each historical episode, the first successful inspection of each check for the correct application gives a label: reward `1` means applicable; reward `0` means inapplicable. A failed report alone gives no individual labels, and an uninspected check is not negative evidence.

## Execution Checklist
1. Read the current `application_id` and profile: `settlement_region` (`domestic`/`overseas`), `settlement_channel` (`direct`/`platform`), `data_access` (`none`/`anonymous`/`personal`), `onsite_service` (Boolean), and `supplier_tier` (`standard`/`premium`). Derive the applicable set before collecting evidence.
2. For each applicable check, call `inspect(application_id, check_id)` using the current application ID and the check letter, not the material handle. The checks are independent and may be inspected in any order. On `observation.ok=true`, confirm the returned `check_id` and save its exact `finding` and `evidence_id`. Continue after any defect. On rejection, read `observation.error` and correct the call if possible without spending the reserved submission call.
3. Before submitting, compare the applicable set, successful inspections, and report entries. Each applicable check must appear once, with its matching current-episode finding and evidence ID. Exclude inapplicable checks. Set the decision to `request_changes` if any applicable finding is defective; use `approve` only if all applicable findings are `consistent`.
4. Call `submit_report(application_id, report)` with the current ID. The report contains `checks`, an array of objects with exactly the string fields `check_id`, `finding`, and `evidence_id`, and `decision`, the decision string. Validate the payload before calling: submission ends the episode even if invalid. `observation.accepted` acknowledges receipt, not correctness.

## Cautions
Live inspections describe material quality, not applicability; a defect does not make a check applicable, and a consistent finding does not make it optional. Repeated inspections do not resolve policy uncertainty. Historical repeats, rejected calls, wrong-application calls, and submission rewards are not labels. All calls count toward the 12-call limit: monitor top-level `remaining_calls` and reserve one call for submission.

Current observations and environment feedback always override this skill.