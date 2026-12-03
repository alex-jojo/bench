<trajectory_skill id="R01">
# Provisional skill: Supplier review (`PR01_multi_v1`)

Use first valid inspection rewards to learn applicability, and use returned findings to evaluate material quality. These are separate: an applicable check can have a defective finding, and an inapplicable check can return `consistent`.

## Applicability

R01 (`P1`) is the only recorded profile: `settlement_region=overseas`, `settlement_channel=direct`, `data_access=personal`, `onsite_service=true`, `supplier_tier=standard`. Its exact applicable set was **A, B, C, E, F**.

- **A — Entity identity:** Required (R01 step 3, reward `1`, `V3`). Never required is ruled out. Always required and required only for `standard` both fit.
- **B — Account ownership:** Required (R01 step 4, reward `1`, `V4`). Never required is ruled out. Always required and required only for `overseas` both fit.
- **C — Direct settlement documents:** Required (R01 step 2, reward `1`, `V2`). Never required is ruled out. `direct` alone and `direct` plus `overseas` both fit, as does always required.
- **D — Platform payment authorization:** Not required (R01 step 6, reward `0`, `V6`), even though the finding was `consistent`. Always required is ruled out. Never required and required only for `platform` both fit; no `platform` case was tested.
- **E — Data processing terms:** Required (R01 step 5, reward `1`, `V5`). Never required is ruled out. Always required, `personal` only, and any `data_access` other than `none` all fit.
- **F — Onsite staff credentials:** Required (R01 step 1, reward `1`, `V1`). Never required is ruled out. `onsite_service=true` alone and that condition plus `standard` both fit, as does always required.

These alternatives are examples, not recovered rules. No governing attribute is established for any check. For every profile that differs from R01, a rule using one changed attribute can disagree with a constant rule while still matching R01, so applicability remains unresolved for each check on that profile.

## Review and submit

1. Evaluate each check independently against the current profile. With more reference records, keep rules using at most two public attributes that fit all labeled cases. On the first successful inspection for the correct application, historical reward `1` means applicable and `0` means inapplicable, even in a failed episode. Repeats, rejected calls, wrong-application calls, and submissions provide no new label; uninspected checks are unobserved. A successful report supplies the exact set. Live rewards are hidden, so neither `ok` nor `finding` resolves an applicability uncertainty.
2. Call `inspect(application_id, check_id)` for each applicable check using the current ID. Save the exact returned `finding` and `evidence_id`. Continue after defects, avoid repeats, and reserve one of the 12 calls for submission. If the reference evidence leaves a check unresolved, do not present a provisional choice as established policy.
3. Call `submit_report(application_id, report)` with each applicable check exactly once in `report.checks`, using the current episode’s `check_id`, `finding`, and `evidence_id`. Set `report.decision` to `request_changes` if any applicable finding is defective, otherwise `approve`.

**R01 failure to avoid:** Step 7 was accepted but graded unsuccessful. The report correctly excluded D and chose `approve` (all applicable findings were `consistent`), but omitted A despite its rewarded inspection at step 3. Inspection, submission acceptance, and report correctness are distinct.
</trajectory_skill>

<trajectory_skill id="R02">
# Provisional skill: Supplier application review

R02 is the only recorded episode. Its profile was `settlement_region: overseas`, `settlement_channel: platform`, `data_access: none`, `onsite_service: true`, and `supplier_tier: premium`. For that full profile, **A, B, D, and F apply; C and E do not**. No attribute varied across the evidence, so no dependency or result for a different profile is established.

## Applicability by check

- **A — Entity identity:** Required (R02 step 1, reward `1`). `Never required` is ruled out; `always required` and conditional rules such as `premium` only remain possible.
- **B — Account ownership:** Required (R02 step 2, reward `1`). `Never required` is ruled out; `always required` and conditional rules such as `overseas` only remain possible.
- **C — Direct settlement documents:** Not required (R02 step 3, reward `0` on the first valid inspection). `Always required` is ruled out. `Never required`, `direct` only, and narrower rules such as `direct` and `domestic` remain possible.
- **D — Platform payment authorization:** Required (R02 step 5, reward `1`). `Never required` is ruled out. `Always required`, `platform` only, and `platform` and `overseas` all fit.
- **E — Data processing terms:** Not required (R02 step 4, reward `0` on the first valid inspection). `Always required` is ruled out. `Never required`, any access other than `none`, and `personal` only all fit; `anonymous` and `personal` were not tested.
- **F — Onsite staff credentials:** Required (R02 step 6, reward `1`). `Never required` is ruled out. `Always required`, `onsite_service: true` only, and `onsite_service: true` plus `premium` all fit.

R02 step 7 was accepted but had `task_success: false`. The report included all four required entries (`A`/`V1`, `B`/`V2`, `D`/`V5`, `F`/`V6`) and correctly omitted E (`V4`), but also included inapplicable C (`V3`). The `approve` decision matched the applicable findings, all `consistent`. The extra entry explains the failure under the report rules; neither acceptance nor submission reward `0` supplies an applicability label.

## Review procedure

1. Evaluate each check separately using the five public attributes. For new evidence, retain only constant or at-most-two-attribute rules that fit all valid labels, including labels from failed episodes. Use the recorded applicability set for an exact profile match; if compatible rules disagree for a different profile, keep that case unresolved rather than treating a plausible rule as established.
2. Call `inspect(application_id, check_id)` with the current application’s IDs. Inspect every applicable check even after finding a defect. Keep applicability separate from material quality: a defective finding can earn `1`, and a `consistent` finding can earn `0`. Only the first successful inspection for the correct application gives a historical label. Repeats, invalid calls, wrong-application calls, and submission give none; an uninspected check is unlabeled by inspection, and live rewards are hidden.
3. Reserve one of the 12 calls for `submit_report(application_id, report)`. Include each applicable check exactly once in `checks`, using its current-episode `check_id`, `finding`, and `evidence_id`. Exclude inapplicable checks. Set `decision` to `request_changes` if any applicable finding is defective, otherwise `approve`.
</trajectory_skill>

<trajectory_skill id="R03">
# Provisional skill: Supplier review (`PR01_multi_v1`)

**Scope.** The only recorded profile, R03, has `settlement_region=domestic`, `settlement_channel=platform`, `data_access=anonymous`, `onsite_service=false`, and `supplier_tier=standard`. Its successful report (R03 step 4) establishes that **exactly A and B apply** to this profile. This transfers to applications with the same five values, not necessarily to applications with different values.

## Applicability by check

- **A — Entity identity: required.** R03 step 3: first successful inspection earned `1`, with `consistent` and `V3`. This rules out “never required”; both “always required” and “required only for `standard`” remain possible.
- **B — Account ownership: required.** R03 step 2: first successful inspection earned `1`, with `consistent` and `V2`. This rules out “never required”; both “always required” and “required only for `domestic`” remain possible.
- **C — Direct settlement documents: not required.** R03 step 1: first successful inspection earned `0` despite returning `consistent` and `V1`. This rules out “always required”; “never required” and “required only for `direct`” remain possible.
- **D — Platform payment authorization: not required.** Not inspected; inferred from the successful exact report at R03 step 4. `platform` alone is not sufficient. “Never required” and “required for overseas platform payments” remain possible.
- **E — Data processing terms: not required.** Not inspected; inferred from R03 step 4. Having any data access is not sufficient. “Never required” and “required only for `personal`” remain possible.
- **F — Onsite staff credentials: not required.** Not inspected; inferred from R03 step 4. This rules out “always required”; “never required” and “required only when `onsite_service=true`” remain possible.

## Apply and report

1. Evaluate each check independently. With additional records, retain all rules using at most two public attributes that fit the evidence, including constant rules. Use first valid inspections (`1` applies, `0` does not) even in failed episodes, and exact check sets from successful reports. Repeats, invalid calls, and submission rewards provide no applicability label. Uninspected checks have no inspection label.
2. Any changed profile is unresolved for all six checks from R03 alone. Seek additional applicability evidence rather than guessing from a check’s name or material finding. Live inspections hide rewards, and a defective finding can still earn `1` historically.
3. Call `inspect(application_id, check_id)` for each applicable check using the current `application_id`. Continue after any defect and reserve one of the 12 calls for `submit_report(application_id, report)`. Include each applicable check exactly once in `report.checks`, with its `check_id`, `finding`, and `evidence_id` from the current episode. Set `decision` to `request_changes` if any applicable finding is defective, otherwise `approve`. Submission acceptance is not a grade.
</trajectory_skill>

<trajectory_skill id="R04">
# Supplier review — provisional applicability skill

**Evidence scope.** `R04` is the only record. Its profile was `settlement_region=overseas`, `settlement_channel=direct`, `data_access=none`, `onsite_service=true`, and `supplier_tier=standard`. The policy is fixed, and each check independently depends on at most two of these attributes. This record does not identify which attributes control any check.

## Applicability by check

- **A — Entity identity:** Required on the recorded profile (`R04` step 2: reward `1`, `consistent`, `V2`). Never-required is ruled out; always-required and conditional rules such as `supplier_tier=standard` remain possible.
- **B — Account ownership:** Uninspected in `R04`; individually unresolved. It could be required on this profile or not.
- **C — Direct settlement documents:** Required on the recorded profile (`R04` step 1: reward `1`, `consistent`, `V1`). Never-required is ruled out. Always-required, `settlement_channel=direct` alone, and direct plus overseas all fit; other profiles are untested.
- **D — Platform payment authorization:** Uninspected in `R04`. A platform-only rule fits the record, but the check name does not establish that `direct` makes D inapplicable.
- **E — Data processing terms:** Uninspected in `R04`. Requiring E only when `data_access` is not `none` fits the record, but `none` does not establish that E is inapplicable.
- **F — Onsite staff credentials:** Required on the recorded profile (`R04` step 3: reward `1`, `consistent`, `V3`). Never-required is ruled out. Always-required, `onsite_service=true` alone, and onsite plus standard all fit; offsite and premium cases are untested.

**What the failed report adds.** `R04` step 4 submitted A, C, and F exactly once with their returned findings and evidence IDs, and used `approve`. The submission was accepted with eight calls left, but `task_success=false`. Under the stated grading rules, **at least one of B, D, or E was required on this profile**: if none applied, the report would have been correct. The record does not identify which one or how many, and it gives no finding for any of them. The submission’s reward `0` is not a negative applicability label. There were no repeated inspections or first-inspection zeroes in `R04`.

## Review procedure

1. Match the current profile against supported rules and labeled observations. For each check, retain every rule using at most two attributes that fits the evidence. If those rules disagree on the current profile, applicability is unresolved; use additional labeled records or policy reference material if available. Do not infer applicability from check names, IDs, or material quality.
2. Use `inspect(application_id, check_id)` with the current ID. Inspect every applicable check, even after a defect, and save its exact `finding` and `evidence_id`. In historical records, only the first successful inspection for the correct application labels applicability (`1` applies, `0` does not); a defect can earn `1`. Live rewards are hidden, so `ok` and `finding` cannot resolve applicability on their own.
3. Reserve one of the 12 calls for `submit_report(application_id, report)`. Include each applicable check exactly once in `report.checks`, with `check_id`, `finding`, and `evidence_id` from this episode. Set `decision` to `request_changes` if any applicable finding is defective; otherwise use `approve`. Submission acceptance confirms receipt, not correctness.
</trajectory_skill>

<trajectory_skill id="R05">
# Supplier review: provisional applicability skill

**Confirmed profile:** R05 had `settlement_region=domestic`, `settlement_channel=direct`, `data_access=personal`, `onsite_service=false`, and `supplier_tier=premium`. For this exact profile, the applicable set is **A, B, E**. R05’s successful report (step 4 and `task_success=true`) establishes that C, D, and F did not apply, even though they were not inspected.

- **A — Entity identity:** Applies on the confirmed profile (R05 step 2, reward 1, `consistent`, `V2`). Always required and premium-only are both compatible; neither is established.
- **B — Account ownership:** Applies on the confirmed profile (R05 step 1, reward 1, `account_owner_mismatch`, `V1`). Always required, domestic-only, and direct-only are compatible; the mismatch is a material defect, not an applicability condition.
- **C — Direct settlement documents:** Does not apply on the confirmed profile (R05 step 4 and outcome). This rules out requiring C for every `direct` application. Requiring both `overseas` and `direct`, or never requiring C, remains possible.
- **D — Platform payment authorization:** Does not apply on the confirmed profile (R05 step 4 and outcome). A `platform`-only rule and a never-required rule both fit; no `platform` profile was tested.
- **E — Data processing terms:** Applies on the confirmed profile (R05 step 3, reward 1, `consistent`, `V3`). Personal-only, any access other than `none`, and always-required rules all fit; `anonymous` and `none` were not tested.
- **F — Onsite staff credentials:** Does not apply on the confirmed profile (R05 step 4 and outcome). Requiring `onsite_service=true` and never requiring F both fit; no onsite profile was tested.

**Apply and submit.** Match on the five public attributes, not on application IDs, evidence IDs, or material quality. This record alone leaves every check unresolved on any different profile. When more records are available, evaluate each check separately: retain rules using at most two attributes that fit every valid label, and treat a new profile as resolved only where those rules agree. Count reward 1 or 0 only on the first successful `inspect` for that check and the correct application, even in a failed episode. Repeats, rejected or wrong-application calls, and submission provide no label. R05’s step 4 reward of 0 was for submission, not an inspection; its successful outcome is what establishes the exact set.

Use `inspect(application_id, check_id)` for each applicable check on the current application. Continue after defects and reserve one of the 12 calls for `submit_report(application_id, report)`. Include each applicable `check_id` exactly once in `report.checks`, with its current `finding` and `evidence_id`. Set `decision` to `request_changes` if any applicable finding is defective and `approve` otherwise. R05 illustrates that a rewarded inspection can find a defect and that `request_changes` can be the correct, successful result.
</trajectory_skill>

<trajectory_skill id="R06">
# Supplier review skill — `PR01_multi_v1`

**Confirmed profile:** `settlement_region=overseas`, `settlement_channel=direct`, `data_access=personal`, `onsite_service=false`, `supplier_tier=premium`. For this profile, the exact applicable set is **A, B, C, E**. In R06, each earned `reward: 1` on its first valid inspection. The step 5 report included exactly those checks and achieved `task_success: true`.

## Applicability by check

- **A — Entity identity:** Required for the confirmed profile (R06 step 4: `consistent`, `V4`). Never required is ruled out; always required and a condition such as `supplier_tier=premium` both fit.
- **B — Account ownership:** Required (R06 step 1: `consistent`, `V1`). Never required is ruled out; always required and an `overseas` condition both fit.
- **C — Direct settlement documents:** Required (R06 step 2: `consistent`, `V2`). Never required is ruled out. `direct` alone and `direct` combined with `overseas` both fit; the record does not isolate either attribute.
- **D — Platform payment authorization:** Not required. D was not inspected, so it has no step reward label; its omission from the successful report establishes inapplicability for this profile (R06 step 5). Always required is ruled out; never required and a `platform` condition both fit.
- **E — Data processing terms:** Required (R06 step 3: `consistent`, `V3`). Never required is ruled out. Both `personal` only and any access other than `none` fit; `anonymous` and `none` were untested.
- **F — Onsite staff credentials:** Not required. F was not inspected; its omission from the successful report establishes inapplicability for this profile (R06 step 5). Always required is ruled out; never required and an `onsite_service=true` condition both fit.

These alternatives are hypotheses, not rules. No other full profile is resolved. For each check independently, retain the constant, one-attribute, and two-attribute rules that fit the evidence. Use additional labeled records or supplied policy material to resolve disagreements before treating an unseen profile as known.

## Review procedure

1. Read the current profile. For an exact match, select A, B, C, and E. For another profile, use supported policy evidence rather than guessing from check names or material quality.
2. Call `inspect(application_id, check_id)` once per applicable check using the current ID. Keep the returned `finding` and `evidence_id`; do not reuse historical IDs. Continue after any defect and reserve one of the 12 calls for submission.
3. Call `submit_report(application_id, report)` with each applicable check exactly once in `checks`, using `check_id`, `finding`, and `evidence_id`. Use `request_changes` if any applicable finding is defective; otherwise use `approve`. R06 step 5 correctly used `approve` because all four findings were `consistent`.

**Feedback discipline:** In historical records, only the first successful inspection of a check on the correct application gives a reward label: `1` means applicable even if defective; `0` means inapplicable. Keep valid labels from failed episodes too. R06 has no repeated inspections or first-inspection zeros; its step 5 zero is a submission reward, not an applicability label. Live rewards are hidden, and `accepted: true` acknowledges receipt rather than report correctness.
</trajectory_skill>

<trajectory_skill id="R07">
# Supplier review: provisional applicability skill

**Verified profile.** In R07 (`P1`), the profile was `settlement_region=domestic`, `settlement_channel=direct`, `data_access=none`, `onsite_service=false`, `supplier_tier=standard`. Only **A and B** applied. The report containing exactly A and B with decision `approve` succeeded (R07 step 4 and `task_success=true`). Use this set for the same five-attribute profile, not for the same application ID.

## Applicability by check

- **A — Entity identity:** Required for the verified profile (R07 step 1: reward `1`, `consistent`, `V1`). This rules out *never required*. Both an unconditional rule and a condition such as `settlement_region=domestic` remain possible.
- **B — Account ownership:** Required for the verified profile (R07 step 3: reward `1`, `consistent`, `V3`). This rules out *never required*. Both an unconditional rule and a condition such as `settlement_channel=direct` remain possible.
- **C — Direct settlement documents:** Not required for the verified profile. It was uninspected; the negative label comes from its omission from the successful report (R07 step 4). Both *always required* and *required for every `direct` application* are ruled out. A narrower rule such as `direct` and `overseas`, or *never required*, remains possible.
- **D — Platform payment authorization:** Not required for the verified profile. It was uninspected and omitted from the successful report (R07 step 4). This rules out *always required*, but leaves *never required* and conditions such as `settlement_channel=platform` untested.
- **E — Data processing terms:** Not required for the verified profile. It was uninspected and omitted from the successful report (R07 step 4). This rules out *always required*; requiring `personal` only, requiring either `anonymous` or `personal`, and *never required* all fit.
- **F — Onsite staff credentials:** Not required for the verified profile (R07 step 2: first valid inspection, reward `0`, despite `consistent`, `V2`). This rules out *always required*. Requiring `onsite_service=true`, requiring both onsite work and `supplier_tier=premium`, and *never required* all fit.

## Review procedure

1. Evaluate each check independently as a fixed function of at most two public attributes. Use the verified set for an exact profile match. For any other profile, R07 alone does not determine any check’s label; use additional labeled records if available and treat remaining hypotheses as tentative. A check’s name, material handle, or returned finding does not establish applicability.
2. In historical records, use reward `1` or `0` as an applicability label only on the first successful `inspect` of that check for the correct application. Repeats, rejected calls, and submission add no label. Uninspected checks have no inspection label, but a successful report establishes the exact set. A failed report does not invalidate its inspection labels or identify the mistake by itself. Live rewards are hidden.
3. Call `inspect(application_id, check_id)` with the current ID for each applicable check. Keep each returned `finding` and `evidence_id`; do not reuse historical values. Finish all applicable checks even after a defect, and reserve one of the 12 calls for submission.
4. Call `submit_report(application_id, report)` with a `checks` array containing exactly one `{check_id, finding, evidence_id}` entry per applicable check and no extras. Set `decision` to `request_changes` if any applicable finding is defective, otherwise `approve`. Receipt (`accepted`) is not proof of correctness.
</trajectory_skill>

<trajectory_skill id="R08">
# Supplier review: provisional applicability skill

Use the five public profile attributes to determine applicability. Determine material validity separately from the current inspection results.

## What the record establishes

R08 is the only supplied trajectory. Its profile was `settlement_region=overseas`, `settlement_channel=direct`, `data_access=anonymous`, `onsite_service=true`, and `supplier_tier=standard`. For that profile, the exact required set is **A, B, C, F**.

- **A — Entity identity:** Required. R08 step 1: first inspection earned `1` and returned `consistent`, `V1`. This rules out “never required”; both “always required” and conditional rules remain possible.
- **B — Account ownership:** Required. R08 step 4: first inspection earned `1` and returned `consistent`, `V4`. “Never required” is ruled out. A rule based on `direct` and one based on `overseas` both fit; the record does not distinguish them.
- **C — Direct settlement documents:** Required. R08 step 2: first inspection earned `1` and returned `consistent`, `V2`. “Never required” is ruled out. `direct` alone and `direct` combined with `overseas` both fit.
- **D — Platform payment authorization:** Not required. R08 step 5 submitted successfully without D. “Always required” is ruled out; “never required” and “required when `settlement_channel=platform`” are both untested alternatives.
- **E — Data processing terms:** Not required. R08 step 5 submitted successfully without E. “Always required” is ruled out; “never required” and “required when `data_access=personal`” are both untested alternatives.
- **F — Onsite staff credentials:** Required. R08 step 3: first inspection earned `1` and returned `consistent`, `V3`. “Never required” is ruled out. `onsite_service=true` alone and that condition combined with `supplier_tier=standard` both fit.

R08 step 5 submitted `approve` and had `task_success=true`. That outcome establishes D and E’s inapplicability; neither was inspected, and submission’s `0` is not an inspection label. No attribute varied in the supplied evidence, so no dependency is established. Under the fixed policy, the same five values imply the same required set, but applicability for each check on any different profile remains unresolved from R08 alone.

## Apply and submit

1. Read the current profile and `application_id`. For each check independently, retain the constant and at-most-two-attribute rules that fit all supplied labels. Treat a new profile as resolved only where the surviving rules agree; seek additional policy evidence where they disagree.
2. When learning from historical episodes, use `1` or `0` only on the first successful `inspect` for that check and the correct application, even in a failed episode. A defective finding can earn `1`. Repeats, rejected or wrong-application calls, and submission add no labels. An uninspected check has no inspection label, but a successful report establishes the exact required set. Live rewards are hidden; inspection success or a material finding alone does not establish applicability.
3. Call `inspect(application_id, check_id)` for every required check, continuing after any defect. Save the current episode’s exact `check_id`, `finding`, and `evidence_id`; never reuse historical IDs or findings. Avoid repeats and reserve one of the 12 calls for submission.
4. Call `submit_report(application_id, report)` with each required check exactly once in `report.checks` and no extras. Set `report.decision` to `request_changes` if any applicable finding is defective; otherwise use `approve`. Receipt (`accepted`) is not proof of correctness.
</trajectory_skill>

<trajectory_skill id="R09">
# Provisional supplier-review skill — `PR01_multi_v1`

**Scope.** R09 is the only supplied trajectory. It establishes the exact applicable set **A, B, D, E, F** for `settlement_region=overseas`, `settlement_channel=platform`, `data_access=personal`, `onsite_service=true`, and `supplier_tier=premium`. It does not identify which attributes drive any check. The policy is fixed, but a constant rule and multiple rules using at most two attributes can fit one profile. The evidence IDs below are historical, not reusable.

## Applicability by check

- **A — Entity identity:** Required here (R09 step 1, reward `1`, `consistent`, `V1`). Never required is ruled out; always required and a rule such as “required for `premium`” both fit.
- **B — Account ownership:** Required here (R09 step 4, reward `1`, `account_owner_mismatch`, `V4`). Never required and requiring `direct` as a prerequisite are ruled out. Always required, `overseas`-triggered, and `premium`-triggered rules remain possible. The mismatch affects the decision, not applicability.
- **C — Direct settlement documents:** Not required here (R09 step 6, reward `0` on the first valid inspection, `consistent`, `V6`). Always required is ruled out. Never required and “required exactly when `settlement_channel=direct`” both fit; no `direct` case was tested.
- **D — Platform payment authorization:** Required here (R09 step 2, reward `1`, `consistent`, `V2`). Never required is ruled out. Always required, “required for `platform`,” and “required for `platform` and `overseas`” all fit.
- **E — Data processing terms:** Required here (R09 step 5, reward `1`, `consistent`, `V5`). Never required is ruled out. Always required, “required for `personal`,” and “required for `anonymous` or `personal`” all fit.
- **F — Onsite staff credentials:** Required here (R09 step 3, reward `1`, `consistent`, `V3`). Never required is ruled out. Always required, “required when `onsite_service=true`,” and “required when `onsite_service=true` and `supplier_tier=premium`” all fit.

**Why R09 failed.** The reviewer inspected every applicable check and correctly chose `request_changes` because of B. But the report omitted D despite its positive inspection (R09 steps 2, 4, and 7). `accepted=true` acknowledged receipt, not correctness; `task_success=false` was not a budget failure. Five calls remained at submission.

## Procedure

1. Read the current profile and evaluate A–F independently. For the exact R09 profile, use the set above. For a different profile, use any additional supplied labeled records to rule out incompatible policies; if the remaining policies disagree, applicability is unresolved. Only a first successful historical inspection of that check on the correct application supplies a reward label. Repeats, rejected calls, wrong-application calls, and submissions supply none; uninspected checks have no inspection label. Live inspection findings do not reveal applicability.
2. Call `inspect(application_id, check_id)` once per applicable check using the current ID. Keep going after a defect. Record the exact returned `finding` and `evidence_id`; do not invent or reuse them. Reserve one of the 12 calls for submission.
3. Before calling `submit_report(application_id, report)`, verify that `report.checks` contains each applicable `check_id` exactly once, with its current `finding` and `evidence_id`, and no inapplicable entries. Set `report.decision` to `request_changes` if any applicable finding is defective, otherwise `approve`.
</trajectory_skill>

<trajectory_skill id="R10">
# Supplier review: provisional applicability skill

**Evidence scope.** R10 is the only recorded episode. Its profile was `settlement_region=domestic`, `settlement_channel=direct`, `data_access=anonymous`, `onsite_service=true`, and `supplier_tier=premium`. The first successful inspections establish that **A, B, and F apply; C, D, and E do not** for this profile. They do not establish which attributes control each check. Under the fixed policy allowing up to two attributes per check, every different profile remains unresolved: a rule could depend on an attribute that changed or give the same result regardless.

## Applicability by check

- **A — Entity identity:** Applies (R10 step 4, reward 1, `V4`). This rules out *never required*. Always required and a condition such as `supplier_tier=premium` both fit.
- **B — Account ownership:** Applies (R10 step 2, reward 1, `V2`). This rules out *never required*. Always required, domestic-only, and direct-only all fit.
- **C — Direct settlement documents:** Does not apply (R10 step 5, reward 0, `V5`). This rules out *always required* and `settlement_channel=direct` as sufficient by itself. Never required and required only for overseas direct settlement both fit.
- **D — Platform payment authorization:** Does not apply (R10 step 1, reward 0, `V1`). This rules out *always required*. Platform-only and never required both fit; no platform case was tested, and direct settlement is not ruled out under other conditions.
- **E — Data processing terms:** Does not apply (R10 step 6, reward 0, `V6`). This rules out *always required* and rules out anonymous access, or any non-`none` access, as sufficient by itself. Personal-only and never required both fit; neither `personal` nor `none` was tested.
- **F — Onsite staff credentials:** Applies (R10 step 3, reward 1, `V3`), even though the finding was `onsite_qualification_invalid`. This rules out *never required*. Always required, onsite-only, and onsite plus premium all fit; onsite service has not been shown to be necessary or sufficient by itself.

## Review procedure

1. Read the current profile and application ID. Evaluate each check separately against the available labeled records. Use only first successful inspections for the correct application as reward-based labels; a repeated or invalid call and a submission provide no label, and an uninspected check is unknown. For a new profile, use additional labeled records or policy guidance to resolve disagreement among plausible rules. Live inspection success and material findings do not reveal applicability.
2. Call `inspect(application_id, check_id)` for each applicable check. Keep its returned `finding` and `evidence_id` from the current episode. Continue after a defect and reserve one of the 12 calls for submission.
3. Call `submit_report(application_id, report)` with `checks` containing each applicable check exactly once, using `check_id`, `finding`, and `evidence_id`. Set `decision` to `request_changes` if any applicable finding is defective, otherwise `approve`.

R10 step 7 was accepted but graded unsuccessful: the report included the inapplicable D (`V1`). The `request_changes` decision was supported by F’s defect. Receipt, applicability, material validity, and report correctness are separate.
</trajectory_skill>

<trajectory_skill id="R11">
# Supplier review: provisional applicability skill

**Scope:** `PR01_multi_v1`. The only recorded profile (`R11`) has `settlement_region=domestic`, `settlement_channel=platform`, `data_access=personal`, `onsite_service=false`, and `supplier_tier=premium`. The fixed policy uses at most two public attributes per check, but this record does not establish which attributes matter.

## Applicability by check

- **A — Entity identity:** Required for the recorded profile (`R11`, step 3, `reward=1`). `subject_identity_mismatch` with `evidence_id=V3` is a defect, not evidence of inapplicability. “Never required” is ruled out; both “always required” and conditional rules such as “required for `premium`” remain possible.
- **B — Account ownership:** Required for the recorded profile (`R11`, step 1, `reward=1`; `consistent`, `V1`). “Never required” is ruled out; “always required” and conditional rules such as “required for `domestic`” remain possible.
- **C — Direct settlement documents:** Unresolved even for the recorded `platform` profile. `R11` ended at step 4 without inspecting C. The check name does not establish a `direct`-only rule.
- **D — Platform payment authorization:** Unresolved even for the recorded `platform` profile. `R11` ended at step 4 without inspecting D. The check name does not establish that `platform` is sufficient.
- **E — Data processing terms:** Required for the recorded profile (`R11`, step 2, `reward=1`; `consistent`, `V2`). “Never required” is ruled out; “always required,” “required for `personal`,” and “required for `anonymous` or `personal`” all fit the evidence.
- **F — Onsite staff credentials:** Unresolved even for `onsite_service=false`. `R11` ended at step 4 without inspecting F. An onsite-only rule is untested, not established.

`R11` failed after `submit_report` was accepted at step 4 with eight calls left. The report omitted required A and used `approve` despite A’s defect; `request_changes` was necessary regardless of whether C, D, or F also applied. The submission’s `reward=0` is not a negative applicability label. There were no repeated inspections or first valid inspections with `reward=0` in this record.

## Review procedure

1. Compare the current profile with the evidence for each check independently. As more records become available, retain the rules consistent with every valid label, including labels from failed episodes. A first successful `inspect` for the correct application gives a historical label of `1` for applicable or `0` for inapplicable. Repeats, rejected calls, submissions, and uninspected checks provide no new label.
2. Treat a new profile’s applicability as established only where the remaining rules agree. Seek more labeled records or policy clarification where they disagree. Live inspection rewards are hidden, so a successful `inspect` or a returned defect does not resolve applicability.
3. Call `inspect(application_id, check_id)` for every applicable check using the current ID. Continue after defects, retain each returned `finding` and `evidence_id`, and reserve one of the 12 calls for submission. Never reuse historical evidence IDs.
4. Call `submit_report(application_id, report)` with exactly one `checks` entry per applicable check, containing `check_id`, `finding`, and `evidence_id`. Set `decision` to `request_changes` if any applicable finding is defective; otherwise use `approve`. An `accepted` response confirms receipt, not correctness.
</trajectory_skill>

<trajectory_skill id="R12">
# Supplier review: provisional applicability skill

R12 is one successful episode. Its application had `settlement_region=overseas`, `settlement_channel=direct`, `data_access=personal`, `onsite_service=true`, and `supplier_tier=premium`. For that profile, the exact required set is **A, B, C, E, F**. The examples below are alternative rules consistent with the record, not rules to apply to other profiles.

- **A — Entity identity:** Required (R12 step 3, first valid inspection reward `1`). Never required is ruled out; always required and a condition such as `supplier_tier=premium` both fit.
- **B — Account ownership:** Required (R12 step 5, reward `1`). Never required is ruled out; always required, `settlement_channel=direct`, and `settlement_region=overseas` all fit.
- **C — Direct settlement documents:** Required (R12 step 4, reward `1`). Never required is ruled out. Always required, direct settlement alone, and direct settlement combined with overseas settlement all fit.
- **D — Platform payment authorization:** Not required for this profile. D was not inspected, so it has no inspection label; its omission from the successful report establishes nonapplicability (R12 step 6). Always required is ruled out; never required and a condition such as `settlement_channel=platform` both fit.
- **E — Data processing terms:** Required (R12 step 2, reward `1`). Never required is ruled out; always required, personal access only, and either `personal` or `anonymous` access all fit.
- **F — Onsite staff credentials:** Required (R12 step 1, reward `1`) despite the finding `onsite_qualification_invalid`. Never required is ruled out; always required, `onsite_service=true` alone, and onsite service combined with `supplier_tier=premium` all fit.

No controlling attribute is identified for any check. For a different profile, each check remains unresolved from R12 alone: a rule based on a changed attribute can fit R12 yet disagree with a constant rule on the new profile.

## Review procedure

1. Evaluate each check independently against the current profile. When more historical records are available, retain constant and one- or two-attribute rules consistent with the evidence. Use rewards from first valid inspections of the correct application, including in failed episodes, and use successful reports as exact applicability sets. A first valid inspection’s `0` is negative evidence; zeros from retries, rejected calls, wrong applications, or submissions are not. R12 step 6’s submission reward `0` does not contradict its successful outcome. A failed outcome alone does not identify a check-level mistake. Seek more labeled evidence when rules disagree; live findings do not resolve applicability.
2. Call `inspect(application_id, check_id)` for each applicable check using the current `application_id`. Save its returned `finding` and `evidence_id`. Finish the other applicable checks even after a defect, as R12 did after step 1. Avoid repeats and reserve one of the 12 calls for submission.
3. Call `submit_report(application_id, report)` with `report.checks` containing each applicable check exactly once, using its `check_id`, `finding`, and `evidence_id` from this episode. Set `report.decision` to `request_changes` if any applicable finding is defective, or `approve` otherwise. R12 step 6 shows that `request_changes` can be a successful review; receipt (`accepted`) alone does not establish correctness.
</trajectory_skill>

<trajectory_skill id="R13">
# Supplier review: provisional applicability skill

R13 is the only recorded episode. Application `P1` had `settlement_region=domestic`, `settlement_channel=platform`, `data_access=anonymous`, `onsite_service=false`, and `supplier_tier=premium`. The labels below establish applicability for **that profile**, not a complete policy.

- **A — Entity identity:** Required. First valid inspection earned `1`; finding `consistent`, `evidence_id` `V3` (R13 step 3). Both an always-required rule and conditional rules such as premium-only fit. Never required is ruled out.
- **B — Account ownership:** Required. First valid inspection earned `1`; finding `consistent`, `evidence_id` `V2` (R13 step 2). Both an always-required rule and conditional rules such as platform-only fit. Never required is ruled out.
- **C — Direct settlement documents:** Unresolved. Not inspected (R13 steps 1–4). The check name does not establish a direct-only rule or rule out applicability on `platform`.
- **D — Platform payment authorization:** Unresolved. Not inspected (R13 steps 1–4). The `platform` profile alone does not establish that D applies.
- **E — Data processing terms:** Unresolved. Not inspected (R13 steps 1–4). Whether `anonymous` access triggers E is untested, not ruled out.
- **F — Onsite staff credentials:** Not required. First valid inspection earned `0` despite finding `consistent`, `evidence_id` `V1` (R13 step 1). Always required is ruled out; never required and conditional rules such as `onsite_service=true` both fit.

R13 step 4 submitted only A with `approve`. The report was accepted but `task_success=false`: omitting B was a definite error. The failure does not tell us whether C, D, or E also applied, or whether `approve` would have been correct in a complete report.

## Apply and submit

1. For each check independently, retain the constant rules and rules over at most two public attributes that fit the historical labels. Use `observation.reward` only on the first successful `inspect` for that check and application: `1` means required, `0` means not required. Repeats, rejected or wrong-application calls, and submission give no label. A successful report establishes the exact applicable set; an uninspected check in a failed episode remains unknown.
2. Apply the retained rules to the current profile. If they disagree, seek corroboration from supplied references and keep the case provisional. Live `inspect` results provide material findings, not applicability labels; neither a consistent finding nor a defect resolves applicability.
3. Call `inspect(application_id, check_id)` for each applicable check using the current application ID. Continue after any defect and reserve one of the 12 calls for `submit_report(application_id, report)`. Include each applicable check exactly once in `report.checks`, with its `check_id` and the exact `finding` and `evidence_id` returned in the current episode. Set `report.decision` to `request_changes` if any applicable finding is defective; otherwise use `approve`.
</trajectory_skill>

<trajectory_skill id="R14">
# Provisional supplier-review skill — PR01_multi_v1

**Scope.** R14 is the only recorded episode. Its profile was `settlement_region=domestic`, `settlement_channel=direct`, `data_access=none`, `onsite_service=true`, and `supplier_tier=premium`. The observations establish labels for this profile, not a complete policy. No attribute has been shown to control any check.

## Applicability

- **A — Entity identity:** Required for this profile (R14 step 1: first valid inspection, reward `1`, `consistent`, `V1`). `never` is ruled out. Both an always-required rule and a conditional rule such as premium-only remain possible.
- **B — Account ownership:** Uninspected in R14. Its individual applicability is unknown; it could be required or not required for this profile.
- **C — Direct settlement documents:** Uninspected in R14. The `direct` channel does not by itself establish that C is required.
- **D — Platform payment authorization:** Not required for this profile (R14 step 3: first valid inspection, reward `0`, `consistent`, `V3`). `always` is ruled out, but both platform-only and never-required rules remain possible. Platform applications were not tested.
- **E — Data processing terms:** Uninspected in R14. `data_access=none` does not establish that E is inapplicable.
- **F — Onsite staff credentials:** Required for this profile (R14 step 2: first valid inspection, reward `1`, `consistent`, `V2`). `never` is ruled out. Onsite-only and always-required both fit; off-site applications were not tested.

**Joint constraint:** R14 step 4 submitted A and F exactly once with their returned findings and evidence IDs, correctly excluded D, and used `approve`. The submission was accepted with eight calls left, but `task_success=false`. Under the stated grading rules, **at least one of B, C, or E was required**. The record does not identify which or how many. If an omitted required check had a defective finding, `request_changes` would also have been needed. The submission's reward `0` is not an applicability label.

## Review procedure

1. Read the five public attributes. For each check separately, retain the rules using at most two attributes that fit the historical labels and the joint constraint above. Use additional labeled records or authoritative policy to resolve disagreements. Never infer a label from an uninspected check, a repeat, a rejected call, or submission. Live `inspect` results give material findings, not applicability labels.
2. Use `inspect(application_id, check_id)` with the current application ID and inspect each required check once. Keep its exact `finding` and `evidence_id` from this episode. A defect does not make a check inapplicable or end the review. If applicability remains unresolved, do not treat an inspection result as resolving it; this record alone cannot guarantee an exact report.
3. Reserve one of the 12 calls for `submit_report(application_id, report)`. In `report.checks`, include each applicable check exactly once with `check_id`, `finding`, and `evidence_id`. Set `decision` to `request_changes` if any applicable finding is defective, otherwise `approve`. Receipt (`accepted=true`) does not establish correctness.
</trajectory_skill>

<trajectory_skill id="R15">
# Supplier review: provisional applicability skill

For `PR01_multi_v1`, the only labeled profile is **R15**: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=anonymous`, `onsite_service=false`, `supplier_tier=premium`. For that exact profile, **A, B, and D apply; C, E, and F do not**. The successful report at R15 step 4 establishes the exact set. C, E, and F were not inspected, so their exclusion is not a zero-reward inspection.

## Applicability by check

- **A — Entity identity:** Required in R15 (step 3: reward `1`, `consistent`, `V3`). Never required is ruled out; always required and a rule such as premium-only both fit.
- **B — Account ownership:** Required in R15 (step 2: reward `1`, `consistent`, `V2`). Never required is ruled out; always required and an overseas-only rule both fit.
- **C — Direct settlement documents:** Not required in R15 (successful report, step 4). Always required is ruled out; never required and a direct-only rule both fit.
- **D — Platform payment authorization:** Required in R15 (step 1: reward `1`, `consistent`, `V1`). Never required is ruled out; always required, platform-only, and overseas-platform rules all fit.
- **E — Data processing terms:** Not required in R15 (successful report, step 4). Always required and “required whenever `data_access` is not `none`” are ruled out because this profile has `anonymous` access. Never required and personal-only both fit.
- **F — Onsite staff credentials:** Not required in R15 (successful report, step 4). Always required is ruled out; never required and a rule requiring `onsite_service=true` both fit.

No attribute is established as decisive for any check. For every different profile, both applicability outcomes remain possible for each check under the allowed rule class.

## Apply and submit

1. Match the current application’s five attributes against the evidence. As more records become available, evaluate each check separately: keep all constant, one-attribute, and two-attribute rules consistent with the labels. Treat a new profile as resolved only when those rules agree. A first successful `inspect` on the correct application gives a historical applicability label (`1` required, `0` not required), even in a failed episode. Repeats, invalid or wrong-application calls, and submission give no new label. R15 step 4’s reward `0` is a submission reward, not a negative inspection. Live inspection success and findings do not resolve applicability because live rewards are hidden; seek additional labeled evidence rather than guessing.
2. Call `inspect(application_id, check_id)` with the current ID for every applicable check. Keep the exact returned `finding` and `evidence_id`; never reuse historical IDs. A defect affects the decision, not applicability. Continue after finding one and reserve one of the 12 calls for submission.
3. Call `submit_report(application_id, report)` with `report.checks` containing exactly one `{check_id, finding, evidence_id}` entry per applicable check and no extras. Set `report.decision` to `request_changes` if any applicable finding is defective, otherwise `approve`. `accepted` acknowledges receipt, not correctness; R15’s `approve` was correct because all three applicable findings were `consistent` and the episode recorded `task_success: true`.
</trajectory_skill>

<trajectory_skill id="R16">
# Provisional skill: Supplier review in `PR01_multi_v1`

Use first valid inspection rewards from historical episodes to infer applicability separately for each check. The only recorded profile, **R16**, has `settlement_region=overseas`, `settlement_channel=platform`, `data_access=none`, `onsite_service=false`, and `supplier_tier=premium`. One profile cannot identify which attributes drive a check.

## Applicability by check

- **A — Entity identity:** Required for this profile (R16 step 1: reward `1`, `consistent`, `V1`). Never required is ruled out; always required and conditional rules that include this profile remain possible.
- **B — Account ownership:** Required for this profile (R16 step 4: reward `1`, `account_owner_mismatch`, `V4`). The defect does not negate applicability. Never required is ruled out; always required and conditional rules that include this profile remain possible.
- **C — Direct settlement documents:** Unresolved even for this profile. R16 did not inspect C before submitting at step 5. A direct-only rule is untested, not established; always required, never required, and other conditional rules remain possible.
- **D — Platform payment authorization:** Required for this profile (R16 step 3: reward `1`, `consistent`, `V3`). A platform-only rule is compatible but unproven; an always-required rule also fits. Never required and direct-only rules are ruled out.
- **E — Data processing terms:** Unresolved even with `data_access=none`. R16 did not inspect E before submitting at step 5. A rule triggered by data access is untested; always required, never required, and other conditional rules remain possible.
- **F — Onsite staff credentials:** Not required for this profile (R16 step 2: first valid inspection, reward `0`, `consistent`, `V2`). Always required is ruled out. Never required and conditional rules such as onsite-only both fit; `onsite_service=true` was not tested.

R16 step 5 submitted A, B, D, and F with `request_changes`. The submission was accepted with seven calls left, but `task_success=false`. F was a confirmed extra; C and E could also have been omissions. B’s applicable defect justified `request_changes`. Receipt and submission reward `0` do not label any check or establish report correctness.

## Review procedure

1. Compare the current five attributes with the labeled records. For each check, retain all fixed Boolean rules using at most two attributes that fit the evidence, including constant rules where compatible. Treat a check as resolved only when all surviving rules agree for the current profile. Use valid inspection labels from failed episodes too; repeats, invalid calls, wrong-application calls, submissions, and uninspected checks provide no label.
2. Use `inspect(application_id, check_id)` with the current application ID for every applicable check, even after finding a defect. For unresolved checks, look for additional supplied policy evidence: live inspection can provide material and findings, but hidden rewards mean it cannot settle applicability by itself. Do not infer applicability from `consistent`, a defect, or the presence of an `evidence_id`.
3. Reserve one of the 12 calls for `submit_report(application_id, report)`. Include each applicable check exactly once in `checks`, with the current episode’s exact `check_id`, `finding`, and `evidence_id`. Set `decision` to `request_changes` if any applicable finding is defective; otherwise use `approve`.
</trajectory_skill>

<trajectory_skill id="R17">
# Supplier review: provisional applicability skill

**Confirmed profile.** R17 recorded `settlement_region=domestic`, `settlement_channel=direct`, `data_access=personal`, `onsite_service=true`, and `supplier_tier=premium`. The successful submission at R17 step 5 establishes that **exactly A, B, E, and F apply** to this profile. The same labels hold for another application with the same profile, regardless of its IDs or material quality.

## Applicability by check

- **A — Required.** R17 step 4: first valid inspection earned `1`, with `consistent`, evidence `V4`. Both an always-required rule and a `premium`-only rule fit.
- **B — Required.** R17 step 1: first valid inspection earned `1`, with `consistent`, evidence `V1`. Both a `direct`-only rule and a `domestic`-and-`direct` rule fit.
- **C — Not required.** R17 step 5 establishes exclusion through the successful report; C was not inspected. This rules out `direct` alone being sufficient. A never-required rule and an `overseas`-and-`direct` rule both fit.
- **D — Not required.** R17 step 5 establishes exclusion through the successful report; D was not inspected. A `platform`-only rule fits, but so does a never-required rule. Platform applications were not tested.
- **E — Required.** R17 step 2: first valid inspection earned `1`, with `consistent`, evidence `V2`. A `personal`-only rule and a rule covering both `anonymous` and `personal` fit.
- **F — Required.** R17 step 3: first valid inspection earned `1`, with `onsite_qualification_invalid`, evidence `V3`. Both an `onsite_service=true` rule and an `onsite_service=true`-and-`premium` rule fit. The defect did not negate applicability; the `request_changes` report succeeded at step 5.

These alternatives are illustrative, not inferred policy. The record does not identify which attributes matter for any check. For every different profile, both applicability outcomes remain possible for each check under the allowed rule class.

## Apply and submit

1. Evaluate each check independently. Keep only rules using zero, one, or two public attributes that fit all available labels. Treat applicability as resolved only when those rules agree for the current profile.
2. Learn from the first valid `inspect` for the correct application in any historical episode, even a failed one: `1` means applicable and `0` means inapplicable. Repeats, rejected or wrong-application calls, and submission give no new label. R17 step 5’s `0` was for submission, not an inspection; C and D are known only from the successful report. Live inspections hide rewards, so a returned finding cannot settle an applicability disagreement.
3. Use `inspect(application_id, check_id)` with the current application ID. Complete all applicable checks even after finding a defect, and reserve one of the 12 calls for `submit_report(application_id, report)`. Include each applicable check exactly once in `report.checks`, copying its current `check_id`, `finding`, and `evidence_id`. Set `decision` to `request_changes` if any applicable finding is defective, otherwise `approve`. Do not reuse historical evidence IDs or invent findings. Submission acceptance confirms receipt, not correctness.
</trajectory_skill>

<trajectory_skill id="R18">
# Provisional supplier-review skill — PR01_multi_v1

Read the five public attributes and evaluate each check independently. The fixed policy uses at most two attributes per check; it does not depend on IDs, material quality, or inspection order.

## Applicability supported by R18

R18 records one profile: `settlement_region=overseas`, `settlement_channel=platform`, `data_access=personal`, `onsite_service=true`, `supplier_tier=standard`. All six inspections were first successful inspections for the correct application.

- **A — Entity identity:** Required (`R18` step 5, reward `1`, `V5`). Always required and `supplier_tier=standard` only both fit; never required is ruled out.
- **B — Account ownership:** Required (`R18` step 3, reward `1`, `V3`) despite `account_owner_mismatch`. An `overseas`-only trigger and a `platform`-only trigger both fit; a `direct`-only trigger and never required are ruled out.
- **C — Direct settlement documents:** Not required (`R18` step 2, reward `0`, `V2`) despite a `consistent` finding. A `direct`-only trigger and never required both fit; always required is ruled out. No `direct` application was tested.
- **D — Platform payment authorization:** Required (`R18` step 1, reward `1`, `V1`). A `platform`-only trigger and always required both fit; never required is ruled out.
- **E — Data processing terms:** Required (`R18` step 4, reward `1`, `V4`). `personal` only and either `anonymous` or `personal` both fit; never required is ruled out.
- **F — Onsite staff credentials:** Required (`R18` step 6, reward `1`, `V6`). `onsite_service=true` alone and `onsite_service=true` combined with `supplier_tier=standard` both fit; never required is ruled out.

These alternatives are examples, not inferred rules. No controlling attribute or applicability result for a different profile is established by R18 alone.

## Review and submit

1. Match the current profile to supported labels. For unresolved profiles, use additional supplied records to narrow the possible rules; do not treat the check name or a live material finding as an applicability label. In historical records, use first valid inspection rewards even from failed episodes: `1` means required and `0` means not required. Repeats, invalid calls, wrong-application calls, and submissions add no label; uninspected checks remain unknown. Live rewards are hidden.
2. Call `inspect(application_id, check_id)` for each applicable check using the current ID. Save the returned `finding` and `evidence_id`. Continue after defects and reserve one of the 12 calls for submission.
3. Call `submit_report(application_id, report)` with `checks` containing exactly one entry per applicable check, each with `check_id`, `finding`, and `evidence_id` from this episode. Set `decision` to `request_changes` if any applicable finding is defective, otherwise `approve`.

**R18 failure lesson:** Step 7 was accepted with five calls left, but `task_success=false`. Every required check had been inspected, and `request_changes` matched B’s defect. The report nevertheless included C, which step 2 had established was inapplicable. Receipt was not correctness, and this was not budget exhaustion.
</trajectory_skill>

<trajectory_skill id="R19">
# Supplier review: provisional applicability skill

Use the five public attributes to infer each check independently. The fixed policy allows each check to depend on at most two attributes; IDs, material quality, and inspection order do not determine applicability.

**Confirmed profile (R19):** `settlement_region=overseas`, `settlement_channel=platform`, `data_access=anonymous`, `onsite_service=false`, `supplier_tier=standard`. The exact applicable set is **A, B, D**. R19 step 4 was accepted and graded `task_success=true`; that grade, not acceptance alone, establishes that the submitted set was exact.

## Applicability by check

- **A — Entity identity: required for this profile.** R19 step 3 earned `1` despite `subject_identity_mismatch` (`V3`). “Never required” is ruled out; always required and conditional rules such as overseas-only both fit.
- **B — Account ownership: required for this profile.** R19 step 1 earned `1` with matching entity IDs (`consistent`, `V1`). A direct-only rule is ruled out because this was a platform application. Always required, overseas-only, and platform-only all fit.
- **C — Direct settlement documents: not required for this profile.** R19 step 4 omitted C from the successful report. C was not inspected, so it has no step reward. Always required is ruled out; direct-only and never required both fit.
- **D — Platform payment authorization: required for this profile.** R19 step 2 earned `1` with a matching authorizing entity and verified signature (`consistent`, `V2`). Platform-only fits, but so do always required and rules involving settlement region. Direct applications remain untested.
- **E — Data processing terms: not required for this profile.** R19 step 4 omitted E; there was no inspection. A rule requiring E for *any* data access is ruled out by `anonymous`. Personal-only and never required both fit.
- **F — Onsite staff credentials: not required for this profile.** R19 step 4 omitted F; there was no inspection. Always required is ruled out; requiring F when `onsite_service=true` and never requiring F both fit.

These are profile-specific conclusions, not a complete policy. For any different profile, the supplied record alone leaves each check unresolved: a constant rule matching the observed label and a rule keyed to a changed attribute can agree on R19 but disagree on the new profile.

## Review procedure

1. Match the current profile against confirmed evidence. With additional records, keep only rules consistent with the labels for each check. The first valid `inspect(application_id, check_id)` for the correct application gives a historical label: `1` applies, `0` does not. Keep those labels even from failed episodes. Repeats, invalid or wrong-application calls, and submission give no new label; an uninspected check is unknown unless the exact set is established by a successful report. Live rewards are hidden, so `observation.ok` and `finding` do not resolve applicability.
2. Inspect every applicable check using the current `application_id`, continuing after defects. Save each returned `check_id`, `finding`, and `evidence_id` from this episode. Avoid repeats and reserve one of the 12 calls for submission.
3. Call `submit_report(application_id, report)` with each applicable check exactly once in `report.checks` and no extras. Set `report.decision` to `request_changes` if any applicable finding is defective, otherwise `approve`. R19 step 4 shows that `request_changes` can be a successful review; its submission reward of `0` is not a failure or an applicability label.
</trajectory_skill>

<trajectory_skill id="R20">
# Supplier review — provisional applicability skill

**Confirmed profile:** R20 recorded `settlement_region=domestic`, `settlement_channel=platform`, `data_access=anonymous`, `onsite_service=true`, and `supplier_tier=premium`. For that exact profile, **A, B, and F apply; C, D, and E do not.** The first valid inspections of B, A, and F each earned reward `1` (R20 steps 1–3). The successful report contained exactly those checks (R20 step 4, `task_success=true`). C, D, and E were not inspected; their exclusions come from the successful report, not from zero-reward inspections.

- **A — Entity identity:** Required (R20 step 2, `consistent`, `V2`). `never required` is ruled out; `always required` and conditional rules that include this profile remain possible.
- **B — Account ownership:** Required (R20 step 1, `consistent`, `V1`). A direct-payment-only rule is ruled out by this `platform` case. An always-required rule and conditional alternatives remain possible.
- **C — Direct settlement documents:** Not required (R20 step 4). A direct-payment-only rule fits, but no `direct` case was observed. Never required and other conditional rules remain possible; always required is ruled out.
- **D — Platform payment authorization:** Not required (R20 step 4). `settlement_channel=platform` alone is not sufficient. Never required or a rule gated by another attribute could explain this result.
- **E — Data processing terms:** Not required (R20 step 4). A rule requiring E for all non-`none` access is ruled out by this `anonymous` case. A `personal`-only rule and never required both fit; neither was established.
- **F — Onsite staff credentials:** Required (R20 step 3, `onsite_qualification_invalid`, `V3`). The defect did not negate applicability. An `onsite_service=true` rule fits, but so do an always-required rule and other conditional rules. No offsite case was observed.

**Apply and submit.** Compare the new profile with the recorded one. Use the confirmed set for an exact match, regardless of IDs or material quality. For other profiles, use any additional policy references or labeled records to narrow each check independently to rules using at most two public attributes. R20 alone leaves every different profile unresolved: it does not establish which attributes matter. Live inspection findings do not reveal applicability, and historical repeat, invalid-call, and submission zeros are not negative labels.

Call `inspect(application_id, check_id)` with the current application ID for each applicable check, continuing after any defect. Reserve one of the 12 calls for `submit_report(application_id, report)`. Include each applicable check exactly once in `report.checks`, with its returned `check_id`, `finding`, and `evidence_id` from the current episode. Set `report.decision` to `request_changes` if any applicable finding is defective, otherwise `approve`. R20 step 4 shows that a correctly reported defect can yield a successful review; `accepted=true` alone only confirms receipt.
</trajectory_skill>