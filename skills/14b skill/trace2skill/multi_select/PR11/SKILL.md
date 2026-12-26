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
These names describe what checks inspect, not whether they are applicable.

**Critical**: Check applicability is determined by profile attributes, not inspection rewards. A first inspection reward=0 does not imply inapplicability - it indicates the check is not required for this application's attributes. The policy is fixed within an instance. Each check may always apply, never apply, or depend on at most two of the five profile attributes.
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


## New Section

## Applicability Rules

### Confirmed Rules (Consistent Across Trajectories)
- **Check C (Direct settlement documents)**: Required when `settlement_channel = direct` (R02, R03, R04)
- **Check D (Platform payment authorization)**: Required when `settlement_channel = platform` (R03, R04, R05, R10)
- **Check E (Data processing terms)**: Required when `data_access ≠ none` (R03, R04, R05, R10)
- **Check F (Onsite staff credentials)**: Required when `onsite_service = true` (R02, R03)

### Unresolved Conditions
- **Check A (Entity identity)**: Always required (R15, R18, R20)
- **Check B (Account ownership)**: No consistent attribute correlation identified (R15 shows no evidence, R17/R18 suggest conflicting conditions). See [references/unresolved-checks.md](references/unresolved-checks.md)
- **Check C (Direct settlement documents)**: No inspection evidence in available records. Requires trajectories with `settlement_channel=direct`.
- **Check D (Platform payment authorization)**: No inspection evidence in available records. Requires analysis of applications with `settlement_channel=platform`.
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
- **Check A (Entity Identity)**: Always required, regardless of attributes (R15, R18, R20).
- **Check F (Onsite Staff Credentials)**: Required when `onsite_service=true` (R15, R17, R18, R20).
- **Check E (Data Processing Terms)**: Required when `data_access ≠ none` (R03, R04, R05, R10). Conflicting evidence suggests `data_access=personal` may be sufficient (R15), but `data_access=anonymous` also requires inspection (R17).

For detailed applicability conditions, see [applicability-evidence](references/applicability-evidence.md).

### Report Completeness Rules
1. Include all checks required by confirmed rules (A, C, D, E, F) and unresolved checks with evidence (B)
2. Never include checks with first inspection reward=0 (inapplicable checks)
3. Complete all applicable checks even if material defects are found
4. Use decision=request_changes if any applicable check has a defective finding

### Critical Workflow Rules
- Complete all applicable checks before submission. Premature submission (as in R12) leads to incomplete reviews and task failure.
- First-inspection reward=0 does not indicate inapplicability (see R12 check D). Only use first-successful-inspection rewards to determine required checks.


## File references/applicability-evidence.md

---
name: applicability-evidence
description: Detailed applicability conditions for PR01 checks based on training records
---

### Check Applicability Conditions (Training Evidence)

| Check ID | Required When | Evidence Source |
|----------|---------------|-----------------|
| A | Always required | R15, R18, R20 |
| B | No consistent pattern | R15, R17, R18 |
| C | settlement_channel=direct | R02, R03, R04 |
| D | settlement_channel=platform | R03, R04, R05, R10 |
| E | data_access ≠ none | R03, R04, R05, R10 |
| F | onsite_service=true | R02, R03 |

### Validation Workflow
1. For checks A: Always inspect
2. For checks C/D/F: Verify attribute conditions match
3. For check E: Inspect if data_access is anonymous or personal
4. For check B: Flag for further analysis due to unresolved conditions

## File references/unresolved-checks.md

---
name: unresolved-checks
description: Open questions about Check B, C, D applicability conditions
---

## Unresolved Check Conditions (as of merged analysis)

### Check B: Account Ownership
- Conflicting evidence: R17 suggests `supplier_tier=premium` and `onsite_service=true`, R18 suggests `settlement_region=overseas`, R20 suggests `supplier_tier=standard`. No definitive pattern identified.

### Check C: Direct Settlement Documents
- No inspection evidence in any trajectory. Requires analysis of applications with `settlement_channel=direct`.

### Check D: Platform Payment Authorization
- No inspection evidence in any trajectory. Requires analysis of applications with `settlement_channel=platform`.

