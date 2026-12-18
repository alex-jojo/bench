---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

- **Section a (Appointment)** is always required.
- **Section b (Onboarding contact)** is always required.
- **Section c (Training schedule)** is required if `cohort_training` is true.
- **Section d (Equipment handover)** is required if `company_equipment` is true **or** `cross_city_move` is true.
- **Section e (Relocation support)** is required if `cross_city_move` is true (regardless of `support_requested`).
- **Section f (Remote access)** is required if `normally_remote` is true.
- **Sections x (Referral award)** and **y (Anniversary benefit)** are excluded unless explicitly linked to the request (no evidence exists in the facts).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.
