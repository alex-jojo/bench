# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a supplier application by determining which checks apply, collecting fresh evidence for every applicable check, and submitting exactly those findings with the correct decision.

## Possible Strategies
Separate applicability from material quality. Under the fixed PR01_multi_v1 policy, use the rules below to select checks before inspecting any materials. If a rule needs verification against historical records, evaluate that check independently: consider constant rules and Boolean truth tables over each choice of one or two profile attributes. Discard candidates that conflict with reliable labels. The current profile is resolved if all surviving candidates agree on it, even if they differ elsewhere.

## Retrieved Lessons
The `pr01-supplier-application-review` reference establishes these rules:

- **A — Entity identity:** Always applies. Compare the applicant’s name with the name on the credential.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Applies only to **overseas + direct** settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to **overseas + platform** settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only to **personal** data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when **onsite_service is true**. Check the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Neither anonymous nor no data access triggers E. Supplier tier does not change the applicable set.

In historical records, a successful report labels the exact applicable set: included checks apply and excluded checks do not. In any episode, the first successful inspection of a check for the correct application labels it independently: reward `1` means applicable and `0` means inapplicable. Failed reports alone give no check-level labels. A check not inspected has no inspection label; repeated, invalid, wrong-application, and submission calls add none.

## Execution Checklist
1. **Read the current application.** Take the `application_id` and all five attributes from the observation: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Do not infer a missing attribute from the task summary. For example, a domestic, direct, anonymous, off-site, premium profile requires only A and B.
2. **Inspect every selected check.** Call `inspect` with the current `application_id` and the applicable `check_id` (A–F), in any order. When `observation.ok` is true, record the returned `check_id`, `finding`, and `evidence_id` exactly. If a call is rejected, read `observation.error` and correct it if the budget permits. Continue after defects. Track `remaining_calls` and reserve one of the 12 calls for submission.
3. **Validate the report.** Match the applicable set against successful current inspections and report entries. Include each applicable check exactly once, with its own returned finding and evidence ID. Include nothing else. Set `decision` to `request_changes` if any applicable finding is defective; otherwise use `approve`.
4. **Submit once.** Call `submit_report` with the current `application_id` and a `report` object containing `checks` and `decision`. Each entry in `checks` has exactly the string fields `check_id`, `finding`, and `evidence_id`. Validate before calling: submission ends the episode even if invalid. `observation.accepted` acknowledges receipt, not correctness.

## Cautions
Live inspections describe the material and hide applicability rewards. A defect, a consistent finding, a material handle, or a check name does not establish applicability. Do not reuse historical findings or evidence IDs, or repeat a successful inspection to try to reveal applicability. If valid historical labels conflict or surviving rules disagree on the current profile, recheck the labels and consult the supplied policy reference rather than treating a guess as established.

Current observations and environment feedback always override this skill.