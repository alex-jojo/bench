# PR01 Supplier Application Review

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which checks apply before evaluating material quality. Inspect every applicable check, then submit exactly those checks with their current findings and evidence IDs.

## Possible Strategies
Use the recovered policy below when the current episode is governed by the same fixed PR01_multi_v1 policy. If trustworthy reference evidence conflicts with a rule, reconstruct that check independently. For each choice of zero, one, or two profile attributes, group historical labels by their values on those attributes. Discard a choice if any group contains both applicable and inapplicable labels. A group with no label can take either value. If all surviving rules agree on the current profile, use that result even if they disagree elsewhere. If they disagree on the current profile, look for more supplied evidence; if none resolves the ambiguity, make a best-supported judgment without treating it as established policy.

## Retrieved Lessons
The historical evidence summarized in `pr01-supplier-application-review` supports these rules:

- **A — Entity identity:** Always applies. Compare the applicant’s name with the credential name.
- **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
- **C — Direct settlement documents:** Applies only to **overseas, direct** settlement. Check the document number, issuer verification record, and validity on the application date.
- **D — Platform payment authorization:** Applies only to **overseas, platform** settlement. Check the authorizing entity and signature verification record.
- **E — Data processing terms:** Applies only to **personal** data access. Check for purpose limitations, access controls, and deletion terms.
- **F — Onsite staff credentials:** Applies only when `onsite_service` is `true`. Check the staff member’s employer and credential validity.

Domestic settlement triggers neither C nor D. Anonymous access does not trigger E, and supplier tier does not affect applicability. For an overseas, direct, anonymous, off-site, standard profile, the applicable set is **A, B, C**.

A successful historical report labels all six checks: included checks apply and omitted checks do not. In any historical episode, the first valid, successful inspection of a check on the correct application labels it: reward `1` means applicable and reward `0` means inapplicable. An uninspected check has no inspection label. A failed report alone does not establish which entries or omissions were wrong.

## Execution Checklist
1. Read the current `application_id` and all five profile attributes from the application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Use the full profile, not a summary that may omit onsite status. Determine the applicable set before inspecting.
2. Call `inspect` for each selected check, passing the current `application_id` and the check’s letter as `check_id`. Checks can be inspected in any order. When `observation.ok` is true, save the returned `check_id`, `finding`, and `evidence_id` verbatim. If rejected, read `observation.error` and correct the call if budget permits. Continue after any defect. Monitor `remaining_calls`: inspections, rejected calls, and submission all count toward the 12-call budget. Reserve one call for submission.
3. Before submitting, compare the applicable set with the successful current inspections and proposed report entries. Each applicable check must appear exactly once with its matching finding and evidence ID; no other check should appear. Set `decision` to `request_changes` if any applicable finding is not `consistent`; otherwise use `approve`.
4. Call `submit_report` with the current `application_id` and a `report` object containing only `checks` and `decision`. Each entry in `checks` must contain only the string fields `check_id`, `finding`, and `evidence_id`. Validate before calling: even an invalid submission can end the episode. `observation.accepted` confirms receipt, not correctness.

## Cautions
Do not infer applicability from check names, material handles, or live findings. Live inspections hide applicability rewards; inspecting extra checks will not resolve a policy uncertainty. A defective material can still be applicable. Historical zero rewards from repeats, rejected calls, wrong-application calls, or submission do not label checks. Never reuse historical findings or evidence IDs in a live report.

Current observations and environment feedback always override this skill.