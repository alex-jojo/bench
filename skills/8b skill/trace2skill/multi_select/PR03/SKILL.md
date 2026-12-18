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



### Policy Enforcement
- All checks must be inspected even if findings are defective
- Settlement_channel directly determines applicability of checks C and D
- First-inspection rewards for checks C, D, E, and F must be explicitly verified based on profile attributes
- Submission occurs only after all required checks are inspected, with findings and evidence from this episode

### Applicability Guidance
Perform checks A and B for all applications. Check D is required only when settlement_channel is "platform". Check C may require inspection when settlement_channel is "direct". Always verify material validity before submission. Check E and F depend on data_access and onsite_service respectively.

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
- **Check A**: Always required (confirmed in R07)
- **Check B**: Required when `settlement_channel` is 'platform' (R12) or `settlement_region`='domestic' and `supplier_tier`='premium' (R11)
- **Check C**: Required when `settlement_channel`='direct' (R11)
- **Check D**: Applicability conditions unresolved in provided records
- **Check E**: Required when `data_access`≠'none' (i.e., 'anonymous' or 'personal') (R10/R11/R12)
- **Check F**: Required when `onsite_service`='true' (R10/R11/R12)

All checks depend on at most two attributes. Defective findings do not exempt checks from inclusion.

### Applicability Checklist
1. **Check F** is required if `onsite_service: true`. Always inspect when `onsite_service: true` regardless of other attributes.
2. **Check D** is required only if `settlement_channel: platform`.
3. **Check C** is required if `settlement_region: overseas` and `settlement_channel: direct`.
4. **Check E** is required if `data_access` is *personal* or *anonymous*.
5. **Checks A, B** are always required for valid applications.

### Applicability Check Workflow
1. Evaluate dependency on at most two attributes using first-successful-inspection reward patterns.
2. Inspect all checks with confirmed applicability (reward=1) and those inspected (reward=0) if conditions are met.
3. Complete all applicable checks regardless of findings; do not stop after defects.
4. Use attribute combinations (e.g., data_access=personal + supplier_tier=premium for Check E) to determine required checks.

### Report submission rule
Include **every applicable check** in the report, regardless of finding validity. Omissions result in task failure.
