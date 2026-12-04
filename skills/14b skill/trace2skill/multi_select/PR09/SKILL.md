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

### First-Inspection Reward Interpretation
A reward=1 on the first successful inspection confirms the check applies to the application, regardless of material validity (trajectory R05, step 5). Defective materials still require inspection and earn reward=1 for applicability.

### Check Applicability Checklist
Before inspecting, verify:
- `data_access` ≠ "none" OR `supplier_tier` = "premium" → Check A
- `settlement_region` = "overseas" + `settlement_channel` = "direct" → Check B
- `settlement_channel` = "direct" → Check C
- `settlement_channel` = "platform" → Check D
- `data_access` = "personal" → Check E
- `onsite_service` = true → Check F

## Learning objective

Recover the applicability rule for each check A, B, C, D, E, and F from the recorded supplier-review attempts.
Relate the public application attributes to the first successful inspection of each check and its process reward. Infer which attributes matter and under which conditions each check is required.
The policy is fixed across applications. Each check's applicability depends on at most two of the five public attributes, not on identifiers, material quality, action order, or other checks' results.
Keep applicability, material validity, process completion, and final report correctness separate. A material defect can receive positive process reward; a correct request_changes decision can be a successful review.
A repeated inspection's zero reward is not evidence of inapplicability. An unperformed check is unobserved. Interpret a zero as negative applicability evidence only for a first successful inspection of that check on the current application.
Use valid inspection feedback from unsuccessful attempts as well as successful ones. Preserve zero-reward observations and repeated calls when they distinguish a rule, a repetition, or a budget failure. An isolated valid observation can disprove a general rule.
Use the inferred rules to select and complete the required checks for a new application. Always perform:
- Check A if `data_access` ≠ "none" OR `supplier_tier` = "premium"
- Check B if `settlement_region` = "overseas" AND `settlement_channel` = "direct"
- Check C if `settlement_channel` = "direct"
- Check D if `settlement_channel` = "platform"
- Check E if `data_access` = "personal"
- Check F if `onsite_service` = true

Submit a report containing only applicable checks, observed findings and evidence IDs, and use `approve` only when all applicable checks show consistent findings.
Ground each claim in the supplied records. Cite trajectory IDs and step numbers. When only one trajectory or limited evidence is supplied, state unresolved conditions rather than guessing a complete policy.
Write the reusable skill in English. Preserve exact tool names, field names, enum values, and evidence identifiers when referring to them.

### Report Inclusion Criteria
- **Include only checks with first-inspection reward 1**: A first-inspection reward of 0 definitively indicates inapplicability (exclude from report, as in R11). Include all checks with first-inspection reward 1, even if findings indicate defects (R14, R19).
- **Mandatory completeness**: Omission of applicable checks (even with defective findings) leads to task failure (R19). Cross-reference all checks against applicability rules before submission.


## Applicability Rules

## Applicability Rules

Each check's applicability depends on specific attribute combinations:
- **Check A** (Entity identity): Required when `data_access` ≠ "none" OR `supplier_tier` = "premium".
- **Check B** (Account ownership): Required when `settlement_region` = "overseas" AND `settlement_channel` = "direct".
- **Check C** (Direct settlement documents): Required when `settlement_channel` = "direct".
- **Check D** (Platform payment authorization): Required when `settlement_channel` = "platform".
- **Check E** (Data processing terms): Required when `data_access` = "personal".
- **Check F** (Onsite staff credentials): Required when `onsite_service` = true.

These rules are derived from multiple success patterns (R05, R15, R17, R18, R20) and must be strictly followed to ensure correct check selection.