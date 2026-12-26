# Complete skill directory

## File SKILL.md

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
submit_report(application_id, report) ends the episode. report has checks and decision; each checks entry has check_id, finding, and evidence_id. Include each applicable check once and use only findings and evidence from this episode's inspections.
Use decision=approve when every applicable material's finding is consistent; otherwise use decision=request_changes. Complete the other applicable checks even after finding a defect.
Extra inspections consume calls and receive no applicability credit. Listing an inapplicable check in the report is incorrect. A full process score alone does not establish a correct report, and accepted=true only acknowledges receipt.
Each episode allows 12 tool calls, including submission and invalid calls. The 12th call may submit; a 12th non-submission exhausts the budget. Every final assistant turn must contain exactly one JSON tool call with tool and arguments.
The records are synthetic action scripts replayed through a deterministic environment. They contain no native thinking or private reasoning. Different trajectories may revisit the same application in fresh, independent sessions; reward and repetition state reset for each trajectory.
The complete applicability policy is not supplied. During skill induction use only public training observations, not private author files, held-out test inputs or answers, or unrelated historical runs. At evaluation use the current application's public initial observation and tool feedback with the frozen learned skill.

## Learning objective

Recover the applicability rule for each check A, B, C, D, E, and F from the recorded supplier-review attempts.
Relate the public application attributes to the first successful inspection of each check and its process reward. Infer which attributes matter and under which conditions each check is required.
The policy is fixed across applications. Each check's applicability depends on at most two of the five public attributes, not on identifiers, material quality, action order, or other checks' results.
Keep applicability, material validity, process completion, and final report correctness separate. A material defect can receive positive process reward; a correct request_changes decision can be a successful review.
A repeated inspection's zero reward is not evidence of inapplicability. An unperformed check is unobserved. Interpret a zero as negative applicability evidence only for a first successful inspection of that check on the current application.
Use valid inspection feedback from unsuccessful attempts as well as successful ones. Preserve zero-reward observations and repeated calls when they distinguish a rule, a repetition, or a budget failure. An isolated valid observation can disprove a general rule.
Use the inferred rules to select and complete the required checks for a new application, then submit a report containing only applicable checks, observed findings and evidence IDs, and the correct decision.
Ground each claim in the supplied records. Cite trajectory IDs and step numbers. When only one trajectory or limited evidence is supplied, state unresolved conditions rather than guessing a complete policy.
Write the reusable skill in English. Preserve exact tool names, field names, enum values, and evidence identifiers when referring to them.


### Applicability Rules
- **Check A (Entity Identity)**: Always required but applies when `supplier_tier = premium` or `data_access = none` (validated in R11/R15/R20)
- **Check B (Account Ownership)**: Required when `supplier_tier = premium` (R11/R17) and `entity_id` matches account owner (R11)
- **Check C (Direct Settlement Documents)**: Required if `settlement_channel = direct` (confirmed in R03/R04)
- **Check D (Platform Payment Authorization)**: Required if `settlement_channel = platform` (confirmed in R05/R10/R18)
- **Check E (Data Processing Terms)**: Required if `data_access = anonymous` (R03/R04/R05/R10) or `data_access = personal` (R15/R17)
- **Check F (Onsite Staff Credentials)**: Required if `onsite_service = true` and `settlement_channel = platform` (R18)

Use first-successful-inspection rewards (1 = required, 0 = not required) as definitive evidence. A reward of 1 means the check applies when its conditions are met.


### Critical Workflow
1. **Inspect all checks** (A-F) in any order using `inspect()`
2. **Complete all applicable checks** before submission, even with defective findings
3. **Verify applicability**: Cross-reference profile attributes with inferred rules to confirm all required checks are inspected
4. **Submit only after** exhausting remaining calls or completing all required checks

> ⚠️ **Submission policy**: submit_report may only be called after inspecting all applicable checks. Extra inspections consume calls but do not affect applicability credit. Omitting checks results in an incorrect report. The final report must include every check that was inspected (regardless of reward) and every check that was not inspected but has a known applicability rule.


## Reference
See [applicability-evidence.md](references/applicability-evidence.md) for detailed evidence of these rules.


## File references/applicability-evidence.md

## Applicability Evidence

### Check A
- **Condition**: `supplier_tier = premium` or `data_access = none`
- **Evidence**: Trajectory R11 (step 2), R15 (step 1), R20 (step 3) reward=1
- **Material**: Valid entity identity confirmed

### Check B
- **Condition**: `supplier_tier = premium` and `entity_id` matches account owner
- **Evidence**: Trajectories R11 (step 1), R17 (step 2) show consistent rewards
- **Material**: Account ownership verified in all cases

### Check C
- **Condition**: `settlement_channel = direct`
- **Evidence**: Trajectory R03 (step 5) reward=1
- **Material**: Direct-settlement documents confirmed

### Check D
- **Condition**: `settlement_channel = platform`
- **Evidence**: Trajectory R05 (step 4), R18 (step 2) reward=1
- **Material**: Platform authorization verified

### Check E
- **Condition**: `data_access = anonymous` or `data_access = personal`
- **Evidence**: Trajectory R03 (step 2), R04 (step 3), R05 (step 1), R10 (step 2), R15 (step 3), R17 (step 1) reward=1
- **Material**: Purpose limitation, access control, and deletion terms verified

### Check F
- **Condition**: `onsite_service = true` and `settlement_channel = platform`
- **Evidence**: Trajectory R18 (step 3) reward=1
- **Material**: Invalid onsite credential found

