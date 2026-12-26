---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section Dependencies
- **a (Appointment)**: Required if `cross_city_move` is true or `cohort_training` is true
- **b (Onboarding contact)**: Always required as a mandatory baseline
- **c (Training schedule)**: Required if `cohort_training` is true
- **d (Equipment handover)**: Required only if `company_equipment` is true
- **e (Relocation support)**: Required if `support_requested` is true AND `cross_city_move` is true
- **f (Remote access)**: Required if `normally_remote` is true
- **x (Referral award)** and **y (Anniversary benefit)**: Never required. Evaluate each catalog entry independently based on these facts.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify each fact against section dependencies
2. Add sections only when fact conditions are explicitly met
3. Cross-check against the five policy facts before finalizing
4. Prioritize rules with explicit policy triggers (e.g., `support_requested` and `cross_city_move` for relocation support)
5. Add sections in this order: a → b → c → d → e → f
6. Confirm no duplicates before submitting
