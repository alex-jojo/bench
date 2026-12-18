---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

- **Section a (Appointment)** is required by default for all onboarding workflows.
- **Section b (Onboarding contact)** is required by default for all onboarding workflows.
- **Section e (Relocation support)** is required if `support_requested` is true, regardless of `cross_city_move`.
- **Section d (Equipment handover)** is required if `company_equipment` is true.
- **Section c (Training schedule)** is required if `cohort_training` is true.
- **Section f (Remote access)** is required if `normally_remote` is true.
- **Sections x (Referral award)** and **y (Anniversary benefit)** are untested and excluded unless explicitly linked to facts (e.g., `referral_program=true` or anniversary eligibility).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.
