---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

- **Section a (Appointment)** is always required for onboarding, regardless of other facts.
- **Section c (Training schedule)** is required if `cohort_training` is true.
- **Section d (Equipment handover)** is required if `company_equipment` is true.
- **Section e (Relocation support)** is required if `cross_city_move` is true, overriding `support_requested` conditions.
- **Section f (Remote access)** is required if `normally_remote` is false.
- **Section x (Referral award)** is required if `support_requested` is true.
- **Section y (Anniversary benefit)** is excluded due to no factual basis.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.
