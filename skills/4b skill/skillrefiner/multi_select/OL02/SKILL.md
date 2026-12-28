---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **a (Appointment)**: Add if there is a start date or cross_city_move is true.
- **e (Relocation support)**: Add if cross_city_move is true and support_requested is true.
- **d (Equipment handover)**: Add if company_equipment is false.
- **f (Remote access)**: Add if normally_remote is true.
- **c (Training schedule)**: Add if cohort_training is true.
- **x (Referral award)**: Not required by policy.
- **y (Anniversary benefit)**: Not required by policy.

## Key Observations
- OL02/R01: cross_city_move is true, support_requested is false → e not added. company_equipment is false → d should be added but not in submission.
- OL02/R04: cross_city_move is true, support_requested is false → e not added. company_equipment is true → d not added (conflict with cluster 1).
- OL02/R09: company_equipment is false → d added (conflict with cluster 1).
- OL02/R11: normally_remote is true → f added (conflict with cluster 1).

## Unresolved Conflicts
- Section d (Equipment handover) rules conflict between cluster 1 and observations.
- Section f (Remote access) rules conflict between cluster 1 and observations.
- Section e (Relocation support) rules conflict between cluster 2 and OL02/R04.
