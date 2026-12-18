---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Required sections
- **a (Appointment)**: Always required for onboarding.
- **b (Onboarding contact)**: Always required for onboarding.
- **c (Training schedule)**: Required if `cohort_training` is true.
- **d (Equipment handover)**: Always required, regardless of `company_equipment` status.
- **e (Relocation support)**: Required only if both `cross_city_move` and `support_requested` are true.
- **f (Remote access)**: Always required, regardless of `normally_remote` status.

### Excluded sections
- **x (Referral award)**: No policy evidence for inclusion.
- **y (Anniversary benefit)**: No policy evidence for inclusion.

### Conditions
- `a` and `b` apply unconditionally.
- `c` applies only when `cohort_training` is true.
- `d` applies unconditionally.
- `e` applies only when `cross_city_move` and `support_requested` are both true.
- `f` applies unconditionally.

