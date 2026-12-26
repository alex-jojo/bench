# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Separate policy applicability from material quality. Inspect every applicable check and submit exactly those checks with findings and evidence IDs from the current episode.

## Possible Strategies
Use the established policy below when the current environment is `PR01_multi_v1`. Read the application ID and all five profile fields from the current observation: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. The task summary can omit a field; omission does not mean `false`.

If you need to reconstruct the policy from history, evaluate A–F independently. For each check, build labels from successful historical reports (included checks apply; excluded checks do not) and from the first valid inspection of that check for the correct historical application (`reward=1` means applicable; `reward=0` means inapplicable). Test constant rules and Boolean rules over every choice of one or two profile attributes. Discard any candidate that assigns different labels to historical profiles with the same values on its chosen attributes. For the current profile, a candidate predicts the label of its matching historical combination; an unseen combination permits either label. If all surviving predictions agree, use that result even if the full rule is not unique. If predictions disagree or no candidate survives, recheck the labels and supplied references rather than treating a guess as policy.

## Retrieved Lessons
The historical evidence summarized in `pr01-supplier-application-review` supports these rules:

- **A — Entity identity:** Always applies. Compare the applicant’s name with the name on the credential.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Applies only to **overseas, direct** settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to **overseas, platform** settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only when `data_access=personal`. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when `onsite_service=true`. Check the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Anonymous access does not trigger E, and supplier tier does not change applicability. For the supplied overseas/direct/personal/offsite/standard profile, the applicable set is **A, B, C, E**. Recompute it for each new application.

## Execution Checklist
1. Read the current `application_id` and profile. Determine the applicable set before inspecting. The episode allows 12 calls total; reserve one for submission.
2. Call `inspect` with the current `application_id` and the selected `check_id` as strings. Inspect each applicable check once successfully, in any order. When `observation.ok` is true, record the returned `check_id`, `finding`, and `evidence_id` exactly. On rejection, read `observation.error` and check the top-level `remaining_calls` before retrying. Continue checking the rest of the applicable set after any defect.
3. Before submitting, verify that `report.checks` contains one object per applicable check and no others. Each object must contain exactly the string fields `check_id`, `finding`, and `evidence_id`, with the values returned for that check in this episode. Set `report.decision` to `request_changes` if any applicable finding is not `consistent`; otherwise use `approve`.
4. Call `submit_report` once with the current `application_id` and the `report` object containing `checks` and `decision`. Validate the payload first: submission ends the episode even if the arguments are invalid.

## Cautions
Live inspections describe materials, not applicability. A material handle, check name, or defect does not prove that a check applies. Historical defects can occur on applicable checks. A failed historical report alone supplies no per-check label; repeated, invalid, wrong-application, and submission calls supply no new label. An uninspected check has no inspection label, though a successful report can establish whether it applied.

Do not reuse historical findings or evidence IDs, substitute material handles for evidence IDs, or include an inapplicable check merely because it was inspected. `observation.accepted` acknowledges receipt, not correctness.

Current observations and environment feedback always override this skill.