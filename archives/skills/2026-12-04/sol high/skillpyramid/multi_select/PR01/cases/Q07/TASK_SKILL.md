# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review a `PR01_multi_v1` supplier application. Determine which checks apply from the application profile, then gather current evidence for those checks. Applicability and material quality are separate: a defective required check still belongs in the report.

## Possible Strategies
Use the historically supported policy below when the current environment is `PR01_multi_v1`. Read all five profile attributes from the current application: `settlement_region` (`domestic` or `overseas`), `settlement_channel` (`direct` or `platform`), `data_access` (`none`, `anonymous`, or `personal`), `onsite_service` (`true` or `false`), and `supplier_tier` (`standard` or `premium`).

- **A — Entity identity:** Always applies. Compare the applicant’s name with the name on the credential.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s entity ID.
- **C — Direct settlement documents:** Applies only to `overseas` + `direct`. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to `overseas` + `platform`. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only when `data_access=personal`. Check that purpose limitations, access controls, and deletion terms are all present.
- **F — Onsite staff credentials:** Applies only when `onsite_service=true`. Check the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Anonymous access does not trigger E, and supplier tier does not change applicability. For example, a domestic, direct, onsite application with no data access requires A, B, and F at either tier.

## Retrieved Lessons
The historical policy in `pr01-supplier-application-review` separates evidence that a check **applies** from evidence that its material is **consistent**. If the reference policy cannot be used as-is, reconstruct applicability from reliable historical labels:

- A report graded successful labels its included checks applicable and all excluded checks inapplicable for that profile. Mere acknowledgment of submission does not establish success.
- In any historical episode, the first successful inspection of a check for the correct application labels it applicable at reward `1` and inapplicable at reward `0`. Ignore repeats, invalid or wrong-application calls, and submission rewards. An uninspected check has no inspection label, and a failed report alone labels no check.
- Evaluate each check independently. Consider constant rules and truth tables over every one- or two-attribute subset. For each subset, project the historical profiles onto those attributes and discard the subset if the same projected values have conflicting labels. Leave unseen combinations unconstrained. If all surviving rules predict the same result for the current profile, use it; if they disagree, look for more supplied evidence. If none survive, recheck the historical labels and whether the records use the same policy. If a judgment call remains necessary, treat it as uncertain.

## Execution Checklist
1. Read the current `application_id` and profile. Select the applicable check IDs before interpreting material findings.
2. Call `inspect` with the current `application_id` and a selected `check_id` (`A`–`F`). Inspect each applicable check once successfully, in any order. When `observation.ok` is `true`, record the returned `observation.check_id`, `observation.finding`, and `observation.evidence_id` exactly. On rejection, read `observation.error` and correct the call if possible without using the reserved submission call. Check the top-level `remaining_calls` after each call; the episode allows 12 calls total, including rejections and submission.
3. Continue inspecting all applicable checks even after a defect. Set `decision` to `request_changes` if any applicable finding differs from `consistent`; otherwise set it to `approve`.
4. Before calling `submit_report`, verify that its arguments contain the current `application_id` and a `report` object with `checks` and `decision`. The `checks` array must contain exactly one object for each applicable check and no others. Each entry must have only the string fields `check_id`, `finding`, and `evidence_id`, matching a successful inspection from this episode. Submit only after verifying the exact set, evidence, and decision.

## Cautions
Live inspections return material findings, not applicability labels. Neither a defect, a successful inspection, nor the presence of a material handle makes a check applicable. Do not use historical evidence IDs or substitute material handles for evidence IDs. Avoid repeats, and reserve one call for submission. Submission ends the episode even if invalid, and `observation.accepted` acknowledges receipt rather than a correct grade.

Current observations and environment feedback always override this skill.