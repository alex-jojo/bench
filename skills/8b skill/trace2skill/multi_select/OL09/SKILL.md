---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section Conditions
- **a (Appointment)**: Required if `cross_city_move` is true or `support_requested` is true
- **b (Onboarding contact)**: Required if `support_requested` is true
- **c (Training schedule)**: Required if `cohort_training` is true
- **d (Equipment handover)**: Required if `company_equipment` is true
- **e (Relocation support)**: Required if `support_requested` is true **and** `cross_city_move` is true
- **f (Remote access)**: Required if `normally_remote` is true **and** `company_equipment` is true
- **x (Referral award)**: Required if `support_requested` is true
- **y (Anniversary benefit)**: Required if `normally_remote` is true

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five facts: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.
2. Cross-reference each fact with section requirements in this order: cross_city_move → support_requested → company_equipment → normally_remote → cohort_training.
3. Add sections explicitly required by matching conditions:
   - Add **a** if `cross_city_move` or `support_requested` is true
   - Add **b** if `support_requested` is true
   - Add **c** if `cohort_training` is true
   - Add **e** if `support_requested` and `cross_city_move` are both true
   - Add **x** if `support_requested` is true
   - Add **f** if `normally_remote` and `company_equipment` are both true
   - Add **d** if `company_equipment` is true
   - Add **y** if `normally_remote` is true
4. Skip sections not directly linked to facts, even if accepted in past trajectories.
5. Validate that all required sections are included before submitting.
