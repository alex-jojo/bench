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


### Applicability Constraints
- Each check depends on at most two attributes.
- Confirmed rules:
  - **C**: `settlement_channel=direct`
  - **D**: `settlement_channel=platform`
  - **E**: `data_access≠none` (anonymous/personal)
  - **F**: `onsite_service=true`
- Unresolved:
  - **A**: Always required (no attribute dependency)
  - **B**: No confirmed attribute dependency (conflicting evidence)

### Report Inclusion Policy
- Only include checks in the report if their first inspection received reward=1.
- Exclude checks with reward=0 even if material is valid (R16, R13).
- Always verify check conditions against the application's public attributes before inspection.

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


### Confirmed Applicability Rules
- **Check C (Direct settlement documents)**: Required when `settlement_channel=direct` (R01-step3, R02, R10, R11, R18, R19).
- **Check D (Platform payment authorization)**: Required when `settlement_channel=platform` (R09, R11, R18, R19).
- **Check F (Onsite staff credentials)**: Required when `onsite_service=true` (R05-steps2-5, R09, R11, R18, R19).
- **Check E (Data processing terms)**: Required when `data_access=anonymous` OR `data_access=personal` (i.e., `data_access≠none`) (R01-step6, R11, R12, R19). Note: R20 shows requirement only for `data_access=personal`, but broader rule includes both.

### Unresolved Dependencies
- **Check A (Entity identity)**: Always required (R01-step2 reward 1), but no public attribute dependency confirmed.
- **Check B (Account ownership)**: Conflicting evidence — Patch 1 suggests `supplier_tier=premium` AND `data_access=personal` (R12), Patch 3 suggests `supplier_tier=premium` OR `onsite_service=true` (R04-R07). No consensus; marked unresolved.

### Report Completeness Requirements
- Include **all checks with reward=1** in the report, even if findings are defective (e.g., Check C in R10). Omitting any applicable check results in task failure.
- Decision must evaluate **all applicable checks**. A defective finding in any applicable check requires decision=request_changes.

- [Applicability evidence details](references/applicability-evidence.md)


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Attribute-specific conditions for check applicability based on historical inspection rewards
---

## Check Applicability Rules

### Check A (Entity identity)
**Required when:** Always required (no public attribute dependency)
**Evidence:** R01-step2 reward 1

### Check B (Account ownership)
**Required when:** Unresolved — conflicting evidence suggests dependencies on `supplier_tier=premium` AND `data_access=personal` (R12) or `supplier_tier=premium` OR `onsite_service=true` (R04-R07)

### Check C (Direct settlement documents)
**Required when:** `settlement_channel=direct`
**Evidence:** R01-step3, R02, R10, R11, R18, R19

### Check D (Platform payment authorization)
**Required when:** `settlement_channel=platform`
**Evidence:** R09, R11, R18, R19

### Check E (Data processing terms)
**Required when:** `data_access=anonymous` OR `data_access=personal` (i.e., `data_access≠none`)
**Evidence:** R01-step6, R11, R12, R19. Note: R20 shows requirement only for `data_access=personal`.

### Check F (Onsite staff credentials)
**Required when:** `onsite_service=true`
**Evidence:** R05-steps2-5, R09, R11, R18, R19

