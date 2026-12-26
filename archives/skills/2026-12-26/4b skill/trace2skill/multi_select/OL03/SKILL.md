---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-to-section mapping
- If `cohort_training` is true, add section `c` (Training schedule)
- If `company_equipment` is true, add section `d` (Equipment handover)
- If `support_requested` is true or `cross_city_move` is true, add section `e` (Relocation support)
- If `normally_remote` is true, add section `f` (Remote access)
- Always add section `b` (Onboarding contact) and `y` (Anniversary benefit)
- Do not add sections `x` (Referral award) or `y` (Anniversary benefit) unless explicitly required by the facts

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check each fact against the five mappings: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`
2. Add sections only when explicitly required by the facts (e.g., `c` for `cohort_training`, `d` for `company_equipment`)
3. Verify that `y` (Anniversary benefit) is only added when `d` or `e` are required
4. Use reward feedback to validate section additions and ensure alignment with task requirements
5. Skip sections not directly tied to the employee's facts (e.g., `x` unless explicitly required)
