---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **a (Appointment)**: Always added. Required for scheduling onboarding steps.
- **b (Onboarding contact)**: Added when cross_city_move is true. Standard onboarding step.
- **c (Training schedule)**: Added when cohort_training is true. Required for training.
- **d (Equipment handover)**: Added when company_equipment is true. Required for equipment issuance.
- **e (Relocation support)**: Added when support_requested is true and cross_city_move is true. Required for relocation support.
- **f (Remote access)**: Added when normally_remote is true. Required for remote work.
- **x (Referral award)**: Added when support_requested is true and cross_city_move is false. Unverified but prioritized.
- **y (Anniversary benefit)**: Added when cross_city_move is true and start date is specific. Unverified but linked to start date.

## Exceptions
- 'e' is excluded if support_requested is false or cross_city_move is false.
- 'd' is required when company_equipment is true, even if cross_city_move is false.
- 'x' and 'y' are untested and added only in unverified cases.
