---
name: multi-select-ol06-r02
description: |
  Provisional Skill with Universal Appointment Reuse
---

### Provisional Skill

**Supported Rules:**  
- **Relocation support (e)** is included when **cross_city_move is true**, even if **support_requested is false** (observed in this case).  
- **Training schedule (c)** is required when **cohort_training is true**.  
- **[reuse skill: universal-appointment-requirement | when: onboarding task initiation | provides: mandatory appointment inclusion]**  

**Unresolved Alternatives:**  
- **Equipment handover (d)** was added despite **company_equipment being false**. This may be due to a policy unrelated to equipment issuance (e.g., procedural requirements for all new hires), but this is untested.  
- **Remote access (f)** was added even though **normally_remote is false**. This could be tied to **cohort_training** (e.g., hybrid training needs), but no explicit rule confirms this.  
- **Referral award (x)** was added without clear factual justification from the request. It may be a default inclusion or tied to an unstated policy.  

**Excluded Possibilities:**  
- **Onboarding contact (b)** and **Anniversary benefit (y)** were not added, consistent with no evidence of their relevance (no mention of contact needs or anniversary-related actions in the request).  

**Citations:**  
- Trajectory `R02` shows inclusion of `e` (Relocation support) despite `support_requested: false` and `cross_city_move: true`.  
- `d` (Equipment handover) was added with `company_equipment: false`, suggesting an untested policy dependency.  
- Task success confirms the draft `[a, c, d, e, f, x]` was valid, but individual section justifications remain partially unresolved.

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

## Verification
Confirm that section "a" is present in the onboarding draft and was rewarded in the task outcome.

## Constraints / Guardrails
- This rule applies to all onboarding tasks without exception
- No other facts or conditions can override the requirement for "a"
- This rule exists independently of other section requirements

## Output
A onboarding draft that includes section "a" (Appointment) as the first required element
