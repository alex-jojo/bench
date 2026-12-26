---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Apply these fixed policy rules:
- **a (Appointment)**: Required if `cohort_training=true`
- **b (Onboarding contact)**: Required if `cross_city_move=true` OR `support_requested=true`
- **c (Training schedule)**: Always required regardless of `cohort_training`
- **d (Equipment handover)**: Required if `company_equipment=true` (excluded if `normally_remote=true`)
- **e (Relocation support)**: Required if `support_requested=true` (excluded if `cross_city_move=true`)
- **f (Remote access)**: Required if `normally_remote=true`
- **x (Referral award)**: Never required
- **y (Anniversary benefit)**: Never required unless explicitly stated in the request

## Procedure

Read the current task, apply the policy, and use the available tools to finish.


### Validation Steps
1. Cross-reference each section's condition with the five facts (`cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`)
2. Only add sections where the policy explicitly requires them based on facts
3. Skip sections with no applicable fact triggers (x, y unless evidence exists)
4. Verify mandatory sections (c) are included when their conditions are met
5. For each catalog entry, explicitly verify if its required condition is met using the five facts and policy
6. Reject any section that lacks explicit evidence or contradicts the policy, even if its name seems relevant
7. DO NOT assume correctness based on rewards. Rewards only indicate first-time addition, not policy compliance.
