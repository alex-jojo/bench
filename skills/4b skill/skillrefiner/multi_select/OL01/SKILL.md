---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Rules
- **a (Appointment)**: Add if the employee has a start date.
- **c (Training schedule)**: Add if cohort_training is true.
- **d (Equipment handover)**: Add if company_equipment is true and cross_city_move is false.
- **e (Relocation support)**: Add if cross_city_move is true and support_requested is true.
- **f (Remote access)**: Add if normally_remote is true.
- **x (Referral award)** and **y (Anniversary benefit)**: Not added unless explicitly supported by evidence.

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.
