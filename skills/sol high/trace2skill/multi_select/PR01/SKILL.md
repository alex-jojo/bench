---
name: pr01-parallel-review
description: Use learned applicability rules to complete an independent supplier review and submit an evidence-grounded report.
---

## Task interface

PR01 is an interactive supplier-admission review task.
The initial observation gives the current application_id, supplier_name, profile, six material handles, and a tool-call budget.
The five public profile attributes and their values are:
- settlement_region: domestic or overseas
- settlement_channel: direct or platform
- data_access: none, anonymous, or personal
- onsite_service: false or true
- supplier_tier: standard or premium
Check meanings: A subject identity; B account ownership; C direct-settlement documents; D platform-payment authorization; E data-processing terms; F onsite personnel qualifications.
These names describe what checks inspect, not whether they are applicable. The policy is fixed within an instance. Each check may always apply, never apply, or depend on at most two of the five profile attributes.
All six checks are independently available from the initial state. No check supplies another check's input or changes any material. Checks may be performed in any order.
inspect(application_id, check_id) returns material facts, finding, and evidence_id. A successful call returns ok=true even when finding reports a defect. A material_handle is not an observed evidence_id.
In training, the first successful inspection of a required check earns 1; repeated, inapplicable, invalid, or wrong-application calls earn 0. Submission earns 0. An actual material defect does not cancel inspection credit. The maximum process score is application-specific.
At test time, process rewards, the required-check count, the applicable set, and terminal correctness are hidden. Do not plan to discover applicability from live test rewards.
Before inspecting, classify all six checks as required, excluded, or unresolved from the current profile and the evidence-supported policy. Use additional supplied records to resolve uncertainty where possible. Do not treat an unresolved or uninspected check as excluded. `ok=true`, `finding=consistent`, and a returned `evidence_id` do not establish applicability.

Reserve one call for submission. Track `remaining_calls` and do not inspect when only the submission call remains. Use the current `application_id` to inspect every required check in any order, even after finding a defect. Save each successful result by `check_id` with its exact `finding` and `evidence_id`.

Before calling `submit_report(application_id, report)`, reconcile `report.checks` against the required set, not the inspection log. Every required check must have been successfully inspected this episode and appear exactly once as an object with the strings `check_id`, `finding`, and `evidence_id` from that inspection. Exclude all other IDs; never reuse historical evidence IDs. Set `report.decision` to `request_changes` if any required finding is defective, and to `approve` otherwise. `submit_report` ends the episode.
Extra inspections consume calls and receive no applicability credit. Listing an inapplicable check in the report is incorrect. A full process score alone does not establish a correct report, and accepted=true only acknowledges receipt.
Each episode allows 12 tool calls, including submission and invalid calls. The 12th call may submit; a 12th non-submission exhausts the budget. Every final assistant turn must contain exactly one JSON tool call with tool and arguments.
The records are synthetic action scripts replayed through a deterministic environment. They contain no native thinking or private reasoning. Different trajectories may revisit the same application in fresh, independent sessions; reward and repetition state reset for each trajectory.
The complete applicability policy is not supplied. During skill induction use only public training observations, not private author files, held-out test inputs or answers, or unrelated historical runs. At evaluation use the current application's public initial observation and tool feedback with the frozen learned skill.

## Learning objective

Recover the applicability rule for each check A, B, C, D, E, and F from the recorded supplier-review attempts.
Relate the public application attributes to the first successful inspection of each check and its process reward. Infer which attributes matter and under which conditions each check is required.
The policy is fixed across applications. Each check's applicability depends on at most two of the five public attributes, not on identifiers, material quality, action order, or other checks' results.
Keep applicability, material validity, process completion, and final report correctness separate. A material defect can receive positive process reward; a correct request_changes decision can be a successful review.
Record each applicability label with the full five-attribute profile, trajectory ID, step, and source. For the first successful `inspect` of a check on the correct application in each episode, `observation.reward=1` means applicable and `observation.reward=0` means inapplicable, regardless of the `finding`. Valid labels count even in failed episodes. Repeats, invalid or wrong-application calls, and submission rewards provide no inspection label; retain such calls only when they explain repetition, rejection, or budget use. An uninspected check has no inspection label.

A report graded `task_success=true` independently establishes the exact applicable set for that profile: included checks apply and omitted checks do not. Keep these report-derived labels separate from inspection rewards. Neither `accepted=true` nor a failed grade assigns individual labels to report entries or omissions. If an otherwise correct report containing only known-applicable checks fails, the failure can imply that at least one check was omitted without identifying which one.

For each check independently, test all attribute sets of size zero, one, or two. Reject a set if two valid labels project to the same value combination with opposite outcomes; one valid counterexample is enough. Leave unseen combinations free to be either applicable or inapplicable. Classify a new profile only if at least one Boolean rule survives and all surviving rules agree there. Otherwise mark it unresolved; if none survive, recheck the labels and profiles. Do not guess from the check name, material quality, inspection order, or hidden live rewards.
Use the inferred rules to select and complete the required checks for a new application, then submit a report containing only applicable checks, observed findings and evidence IDs, and the correct decision.
Ground each claim in the supplied records. Cite trajectory IDs and step numbers. When only one trajectory or limited evidence is supplied, state unresolved conditions rather than guessing a complete policy.
Write the reusable skill in English. Preserve exact tool names, field names, enum values, and evidence identifiers when referring to them.


## New Section

## Learned policy and historical evidence

The combined records determine the following policy under the two-attribute limit. Use it for the current profile, not by matching `application_id`.

- **A and B:** Always required. For each check, the positive labels in R01 steps 3–4, R02 steps 1–2, R07 steps 1 and 3, R10 steps 2 and 4, R11 steps 1 and 3, and R19 steps 1 and 3 cover every value combination of every attribute pair. No allowed rule can introduce a negative label on an unseen full profile.
- **C:** Required exactly when `settlement_region=overseas` and `settlement_channel=direct`. R05 step 4 versus R06 step 2 isolates region; R01 step 2 versus R18 step 2 isolates channel. Those comparisons and R03 step 1 fix all four region/channel combinations.
- **D:** Required exactly when `settlement_region=overseas` and `settlement_channel=platform`. R03 step 4 versus R19 step 2 isolates region; R01 step 6 versus R18 step 1 isolates channel. Those comparisons and R10 step 1 fix all four region/channel combinations.
- **E:** Required exactly when `data_access=personal`. R02 step 4 versus R09 step 5 isolates `data_access`. R01 step 5, R02 step 4, R07 step 4, R10 step 6, R11 step 2, and R19 step 4 cover each combination of `data_access` with every possible second attribute; all show the same personal-only rule.
- **F:** Required exactly when `onsite_service=true`. R02 step 6 versus R16 step 2 isolates `onsite_service`. R01 step 1, R02 step 6, R03 step 4, R06 step 5, R07 step 2, and R10 step 3 cover each combination of `onsite_service` with every possible second attribute; all agree with the onsite-only rule.

### Trajectory ledger

Profiles list `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` in that order. `+` and `-` denote first-inspection rewards 1 and 0; `A@3:V3` means check A at step 3 with historical `evidence_id=V3`. Negatives from successful report omissions are stated separately. Obtain fresh evidence IDs in every episode.

- **R01** (`overseas, direct, personal, true, standard`): + F@1, C@2, A@3:V3, B@4, E@5; - D@6. The accepted step 7 report failed because it omitted A, whose finding was `consistent`. D's `consistent` finding did not make it applicable.
- **R02** (`overseas, platform, none, true, premium`): + A@1:V1, B@2:V2, D@5:V5, F@6:V6; - C@3:V3, E@4:V4. The failed step 7 report included C despite its zero-reward first inspection; `consistent` did not make it applicable.
- **R03** (`domestic, platform, anonymous, false, standard`): + B@2:V2, A@3:V3; - C@1:V1. All three findings were `consistent`. The successful step 4 `approve` report included only A and B, confirming C's exclusion and labeling uninspected D, E, and F inapplicable.
- **R04** (`overseas, direct, none, true, standard`): + C@1:V1, A@2:V2, F@3:V3, all `consistent`. Step 4 submitted only those checks with `approve`; it was accepted with eight calls left but failed. The failure alone says at least one of uninspected B, D, and E was required; the combined policy identifies B.
- **R05** (`domestic, direct, personal, false, premium`): + B@1:V1, A@2:V2, E@3:V3. B returned `account_owner_mismatch`; A and E were still inspected. The successful step 4 `request_changes` report establishes that uninspected C, D, and F did not apply.
- **R06** (`overseas, direct, personal, false, premium`): + B@1, C@2, E@3, A@4. The successful step 5 report establishes that uninspected D and F did not apply.
- **R07** (`domestic, direct, none, false, standard`): + A@1:V1, B@3:V3; - F@2:V2. All three findings were `consistent`. The successful step 4 `approve` report correctly excluded inspected F and establishes that uninspected C, D, and E did not apply.
- **R08** (`overseas, direct, anonymous, true, standard`): + A@1, C@2, F@3, B@4. The successful step 5 report establishes that uninspected D and E did not apply.
- **R09** (`overseas, platform, personal, true, premium`): + A@1, D@2:V2, F@3, B@4, E@5; - C@6. The accepted step 7 report failed because it omitted D, whose finding was `consistent`. C was correctly excluded despite its `consistent` finding.
- **R10** (`domestic, direct, anonymous, true, premium`): + B@2, F@3:V3, A@4; - D@1, C@5, E@6. F returned `onsite_qualification_invalid`, warranting `request_changes`. The accepted step 7 report failed because it also included D, whose `consistent` finding did not make it applicable.
- **R11** (`domestic, platform, personal, false, premium`): + B@1, E@2, A@3:V3. B and E were `consistent`; A returned `subject_identity_mismatch`. Step 4 omitted A and submitted `approve` with eight calls left. A belonged in the report and required `request_changes`. C, D, and F were uninspected; the combined policy also requires D.
- **R12** (`overseas, direct, personal, true, premium`): + F@1:V1, E@2, A@3, C@4, B@5. F returned `onsite_qualification_invalid` first, but the review completed the other four checks and succeeded with `request_changes` at step 6. The report establishes that uninspected D did not apply.
- **R13** (`domestic, platform, anonymous, false, premium`): + B@2:V2, A@3:V3; - F@1. The accepted step 4 report listed only A and failed with eight calls left; it omitted B despite B's `consistent` finding. C, D, and E were uninspected.
- **R14** (`domestic, direct, none, true, premium`): + A@1:V1, F@2:V2; - D@3:V3. All three findings were `consistent`. The accepted step 4 `approve` report listed only A and F and failed. The failure alone says at least one of uninspected B, C, and E was required; the combined policy identifies B.
- **R15** (`overseas, platform, anonymous, false, premium`): + D@1, B@2, A@3. The successful step 4 report establishes that uninspected C, E, and F did not apply.
- **R16** (`overseas, platform, none, false, premium`): + A@1, D@3, B@4; - F@2:V2. Step 5 incorrectly included F despite its zero-reward first inspection and `consistent` finding. B's `account_owner_mismatch` still warranted `request_changes`. C and E were uninspected.
- **R17** (`domestic, direct, personal, true, premium`): + B@1, E@2, F@3:V3, A@4. After F returned `onsite_qualification_invalid`, the review still inspected A and succeeded with `request_changes` at step 5. The report establishes that uninspected C and D did not apply.
- **R18** (`overseas, platform, personal, true, standard`): + D@1, B@3:V3, E@4, A@5, F@6; - C@2:V2. All required checks were inspected. B's `account_owner_mismatch` justified `request_changes`, but the step 7 report failed by also including C with a `consistent` finding.
- **R19** (`overseas, platform, anonymous, false, standard`): + B@1, D@2, A@3:V3. A returned `subject_identity_mismatch`; the successful step 4 `request_changes` report copied the exact finding and evidence ID and establishes that uninspected C, E, and F did not apply.
- **R20** (`domestic, platform, anonymous, true, premium`): + B@1, A@2, F@3:V3. The successful step 4 `request_changes` report included F's `onsite_qualification_invalid` alongside the two `consistent` findings and establishes that uninspected C, D, and E did not apply.