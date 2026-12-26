---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section Dependencies
- **a (Appointment)**: Always required
- **b (Onboarding contact)**: Always required
- **e (Relocation support)**: Add if `cross_city_move` is true (overrides `support_requested`) or `support_requested` is true
- **d (Equipment handover)**: Add if `company_equipment` is true
- **c (Training schedule)**: Add if `cohort_training` is true
- **f (Remote access)**: Add if `company_equipment` is true (overrides `normally_remote` status)
- **x (Referral award)**: Never required
- **y (Anniversary benefit)**: Never required

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify facts in this order: `cross_city_move` → `support_requested` → `company_equipment` → `cohort_training` → `normally_remote`
2. Apply rules strictly: Add sections only for explicitly true conditions
3. Use `add_section` for matching conditions
4. Submit only when all required sections are added exactly once
5. Reject any section not matching defined dependencies
