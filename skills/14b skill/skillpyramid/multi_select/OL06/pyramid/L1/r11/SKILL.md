---
name: multi-select-ol06-r11
description: |
  Provisional Skill with universal appointment requirement delegation
---

### Provisional Skill

**Supported Rules:**
- **Relocation support (e)** is included when **cross_city_move is true**, regardless of **support_requested** status. (Observed in trajectory R11: cross_city_move=true, support_requested=false, yet e was added and rewarded.)
- **Training schedule (c)** is required when **company_equipment is true**. (Observed in trajectory R11: company_equipment=true, c was added and rewarded.)
- **Remote access (f)** is included when **company_equipment is true**. (Observed in trajectory R11: company_equipment=true, f was added and rewarded.)
- [reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]

**Unresolved Alternatives:**
- **Referral award (x)** was added in trajectory R11 but lacks a clear factual trigger (e.g., no mention of referrals in the request). This may be an untested possibility or based on unstated policy rules. The evidence does not rule out x in this case.

**Excluded Possibilities:**
- **Relocation support (e)** is not excluded when **support_requested is false** (trajectory R11 shows e was included despite this).
- **Training schedule (c)** is not excluded when **cohort_training is false** (trajectory R11 shows c was included despite cohort_training=false).

**Note:** A single example cannot establish universal rules. For instance, while e was added for cross_city_move=true, it is unclear if this applies universally. Similarly, x's inclusion may depend on unstated conditions.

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
