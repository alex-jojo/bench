---
name: pr01-supplier-application-review
description: |
  Determine the applicable checks under the fixed PR01_multi_v1 policy and submit an exact, evidence-backed supplier review.
---

# PR01 Supplier Application Review

## Purpose

Determine which checks apply before evaluating material quality. Inspect every applicable check, even after finding a defect, and submit exactly those checks with their current findings and evidence IDs.

## When to Use

Use for supplier applications governed by `PR01_multi_v1`. The policy is fixed across applications. Each check is a Boolean function of at most two public attributes and does not depend on IDs, material quality, or inspection order.

## Inputs / Expected Context

Read the current `application_id` and these five attributes:

- `settlement_region`: `domestic` for payments settled domestically, otherwise `overseas`.
- `settlement_channel`: `direct` for direct payment or `platform` for payment through a platform.
- `data_access`: `none`, `anonymous`, or `personal`.
- `onsite_service`: `true` if supplier staff will work on site; `false` if all services are off site.
- `supplier_tier`: `standard` or `premium`, as named in the application.

Use `inspect(application_id, check_id)` and `submit_report(application_id, report)`. The episode allows 12 calls total, including rejected calls and submission.

## Workflow

1. **Select the applicable checks.** The combined historical evidence identifies one applicability function per check across all 48 possible profiles:

   - **A — Entity identity:** Always applies. Compare the applicant’s name with the name on the credential.
   - **B — Account ownership:** Always applies. Compare the account owner’s entity ID with the applicant’s.
   - **C — Direct settlement documents:** Applies exactly when settlement is `overseas` and `direct`. Check the document number, issuer verification record, and validity on the application date.
   - **D — Platform payment authorization:** Applies exactly when settlement is `overseas` and through a `platform`. Check the authorizing entity and signature verification record.
   - **E — Data processing terms:** Applies exactly when `data_access=personal`. Check that purpose limitations, access controls, and deletion terms are all present.
   - **F — Onsite staff credentials:** Applies exactly when `onsite_service=true`. Check the staff member’s employer and credential validity.

   Domestic payments require neither C nor D. Overseas payments require exactly one, according to the channel. Anonymous access does not trigger E. Supplier tier does not affect the set.

2. **Collect current evidence.** Inspect each selected check using the current application ID. The checks are independent and may be inspected in any order. On `observation.ok=true`, save the returned `check_id`, `finding`, and `evidence_id` exactly. On rejection, read `observation.error`, correct the call if possible, and check the remaining budget. Continue through the full set after any defect. Avoid repeats and reserve one call for submission.

3. **Submit the exact set.** Call `submit_report(application_id, report)` with a `checks` array containing one object per applicable check. Each object has the string fields `check_id`, `finding`, and `evidence_id` from this episode. Set `report.decision` to `request_changes` if any applicable finding is defective; otherwise set it to `approve`.

## Verification

Before submitting, compare the selected set, successful current inspections, and report entries. Every applicable check must appear once, with the matching finding and evidence ID; no inapplicable check may appear. Verify the decision against all applicable findings, not just the first one inspected.

### Historical evidence and policy reconstruction

In the ledger below, profiles are ordered as **region / channel / data access / onsite / tier**. The signed checks are first valid inspections in step order, starting at step 1: `+` means reward `1` and applicable; `-` means reward `0` and inapplicable. An explicitly exact set comes from a successful report and labels both its included and excluded checks, including those never inspected.

- **R01** `overseas / direct / personal / true / standard`: `F+ C+ A+ B+ E+ D-`.
- **R02** `overseas / platform / none / true / premium`: `A+ B+ C- E- D+ F+`.
- **R03** `domestic / platform / anonymous / false / standard`: `C- B+ A+`; step 4 exact set **A, B**.
- **R04** `overseas / direct / none / true / standard`: `C+ A+ F+`; step 4 failure implies **B or D or E** applies.
- **R05** `domestic / direct / personal / false / premium`: `B+ A+ E+`; step 4 exact set **A, B, E**.
- **R06** `overseas / direct / personal / false / premium`: `B+ C+ E+ A+`; step 5 exact set **A, B, C, E**.
- **R07** `domestic / direct / none / false / standard`: `A+ F- B+`; step 4 exact set **A, B**.
- **R08** `overseas / direct / anonymous / true / standard`: `A+ C+ F+ B+`; step 5 exact set **A, B, C, F**.
- **R09** `overseas / platform / personal / true / premium`: `A+ D+ F+ B+ E+ C-`.
- **R10** `domestic / direct / anonymous / true / premium`: `D- B+ F+ A+ C- E-`.
- **R11** `domestic / platform / personal / false / premium`: `B+ E+ A+`.
- **R12** `overseas / direct / personal / true / premium`: `F+ E+ A+ C+ B+`; step 6 exact set **A, B, C, E, F**.
- **R13** `domestic / platform / anonymous / false / premium`: `F- B+ A+`.
- **R14** `domestic / direct / none / true / premium`: `A+ F+ D-`; step 4 failure implies **B or C or E** applies.
- **R15** `overseas / platform / anonymous / false / premium`: `D+ B+ A+`; step 4 exact set **A, B, D**.
- **R16** `overseas / platform / none / false / premium`: `A+ F- D+ B+`.
- **R17** `domestic / direct / personal / true / premium`: `B+ E+ F+ A+`; step 5 exact set **A, B, E, F**.
- **R18** `overseas / platform / personal / true / standard`: `D+ C- B+ E+ A+ F+`.
- **R19** `overseas / platform / anonymous / false / standard`: `B+ D+ A+`; step 4 exact set **A, B, D**.
- **R20** `domestic / platform / anonymous / true / premium`: `B+ A+ F+`; step 4 exact set **A, B, F**.

To reproduce the inference, evaluate each check independently. For each choice of zero, one, or two attributes, project the labels onto those attributes. Reject a choice if one projected value tuple has conflicting labels; otherwise consider both outputs for any unlabeled tuple. Compare surviving truth tables over all 48 profiles, treating equivalent tables as one function. With the labels above, only the listed function survives for each check. The resulting policy also satisfies both joint constraints: B applies in R04 and R14. In those episodes the submitted entries and decision would have been correct if no other check applied, so the failure establishes a disjunction, not an individual label for B or any other uninspected check.

## Constraints / Guardrails

- Only the first successful historical inspection of a check on the correct application supplies a reward label, even in a failed episode. Repeats, rejected calls, wrong-application calls, and submission provide no such label. An uninspected check has no inspection label; an exact successful report can still establish its applicability.
- A failed report alone does not identify a mistake. Infer a joint constraint only after ruling out other reasons the report would fail if the submitted set were exact. If reference evidence conflicts, verify profiles, call validity, and policy version; do not present a disputed rule as established.
- Live rewards are hidden. `observation.ok`, the presence of an evidence ID, and the material finding do not reveal applicability. A `consistent` finding can come from an inapplicable check. Applicable defects observed in the records include `subject_identity_mismatch`, `account_owner_mismatch`, and `onsite_qualification_invalid`.
- Never reuse historical findings or evidence IDs. Do not omit an applicable entry because its inspection is already complete or because another check is defective. R01 and R09 omitted required entries even though their decisions were correct. R02, R10, R16, and R18 included known inapplicable entries. R11 both omitted defective A and incorrectly used `approve`.
- Use `remaining_calls` to protect the submission call. `accepted=true` confirms receipt, not correctness. A sound `request_changes` report can succeed; a submission reward of `0` is neither a check label nor a grade.

## Output

A submitted report containing exactly the applicable checks, each with its current finding and evidence ID, and one decision: `approve` or `request_changes`.
