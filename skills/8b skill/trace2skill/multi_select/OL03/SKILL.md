---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Mandatory sections:
- **a (Appointment)**: Always required
- **b (Onboarding contact)**: Always required

### Conditional requirements:
- **c (Training schedule)**: Required if `cohort_training` is true
- **d (Equipment handover)**: Required if `company_equipment` is true OR `cross_city_move` is true
- **e (Relocation support)**: Required if `cross_city_move` is true (overrides `support_requested`), OR if `support_requested` is true
- **f (Remote access)**: Required if `normally_remote` is true
- Sections 'x' and 'y' are never required.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Always add **a** and **b** unconditionally.
2. Check facts in this priority order: `cross_city_move` → `support_requested` → `company_equipment` → `normally_remote` → `cohort_training`.
3. Add **c** if `cohort_training` is true.
4. Add **d** if `company_equipment` is true OR `cross_city_move` is true.
5. Add **e** if `cross_city_move` is true (overrides `support_requested`) OR if `support_requested` is true.
6. Add **f** if `normally_remote` is true.
7. Submit only when all required sections are included and verified.
