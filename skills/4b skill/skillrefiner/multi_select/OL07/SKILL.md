---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- Section `a` (Appointment) is always required.
- Section `b` (Onboarding contact) is required when `cross_city_move` is true.
- Section `c` (Training schedule) is required when `cohort_training` is true.
- Section `d` (Equipment handover) is required when `company_equipment` is true.
- Section `e` (Relocation support) is required when `support_requested` is true.
- Section `f` (Remote access) is required when `normally_remote` is true.

## Notes
- Sections `x` (Referral award) and `y` (Anniversary benefit) are not required by explicit facts.
- Conflicts between observations and policy are resolved by prioritizing the most consistent evidence.
- Overlapping conditions (e.g., `support_requested` and `cross_city_move`) are handled by the primary fact rule.
