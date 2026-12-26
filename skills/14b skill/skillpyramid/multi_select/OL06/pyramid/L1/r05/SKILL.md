---
name: multi-select-ol06-r05
description: |
  Provisional Skill for Onboarding Section Selection with Universal Appointment Reference
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules and Applicability**  
- **Always Include**: Sections `b` (Onboarding contact), `c` (Training schedule), and `d` (Equipment handover) are consistently added in this case. Section `a` (Appointment) is universally required through [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory inclusion of Appointment section]. These likely correspond to universal onboarding steps, as they were included regardless of specific employee conditions.  
- **Conditional Inclusion**: Sections `x` (Referral award) and `y` (Anniversary benefit) were added here, though their relevance to the request (e.g., relocation support, remote work) is unclear. This may indicate a policy requiring these sections for all new hires, or they could be linked to unobserved factors (e.g., tenure, role-specific bonuses).  

**Evidence and Exclusions**  
- **Confirmed Exclusions**:  
  - Section `e` (Relocation support) was not added despite `support_requested` being true. This contradicts intuitive expectations but aligns with the policy’s warning against assuming section requirements based on name alone.  
  - Section `f` (Remote access) was omitted even though `normally_remote` is true. This suggests the policy does not automatically trigger `f` for remote workers.  
- **Untested Possibilities**:  
  - Whether `e` should replace `x`/`y` in relocation cases (e.g., if `support_requested` is true).  
  - Whether `x`/`y` are always required, or if their inclusion here was coincidental.  

**Unresolved Cases**  
- The inclusion of `x` and `y` lacks direct linkage to the observed facts (`cross_city_move`, `support_requested`, etc.). Alternative explanations (e.g., role-specific defaults, unrelated policy triggers) remain plausible.  

**Cited Trajectory**  
- **ID**: R05  
- **Observations**: Sections `a`, `b`, `c`, `d`, `x`, `y` were added and submitted successfully. The draft included no duplicates or errors, and `task_success` was true.  

**Note**: This skill reflects patterns from a single episode. Further data is needed to confirm rules about `x`, `y`, or the exclusion of `e`/`f`.

--- SKILL 2 ---
name: universal-appointment-requirement
description: Appointment (a) is universally required for all onboarding tasks regardless of other conditions

# Universal Appointment Requirement

## Purpose
Ensure the Appointment section (a) is always included in onboarding workflows as a mandatory step.

## When to Use
Whenever any onboarding task is initiated, regardless of employee-specific facts or conditions.

## Inputs / Expected Context
None - this is a policy rule that applies unconditionally to all onboarding tasks.

## Workflow
1. [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]
2. Include section "a" (Appointment) in the onboarding draft
3. Do not exclude "a" based on any employee facts or policy conditions

## Verification
Confirm that section "a" is present in the onboarding draft and was rewarded in the task outcome.

## Constraints / Guardrails
- This rule applies to all onboarding tasks without exception
- No other facts or conditions can override the requirement for "a"
- This rule exists independently of other section requirements

## Output
A onboarding draft that includes section "a" (Appointment) as the first required element
