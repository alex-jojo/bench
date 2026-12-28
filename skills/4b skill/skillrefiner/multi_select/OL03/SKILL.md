---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **a (Appointment)**: Always added.
- **b (Onboarding contact)**: Added if cross_city_move is true.
- **c (Training schedule)**: Added if cohort_training is true and cross_city_move is false.
- **d (Equipment handover)**: Added if company_equipment is true.
- **e (Relocation support)**: Added if cross_city_move is true and normally_remote is false.
- **f (Remote access)**: Added if normally_remote is true.
- **y (Anniversary benefit)**: Added if normally_remote is true.

## Key Observations
- OL03/R01: e added despite cross_city_move false and support_requested false.
- OL03/R09: e added despite support_requested false and cross_city_move true.
- OL03/R16: e added despite cross_city_move false and support_requested false.
- OL03/R19: e not added despite cross_city_move false and normally_remote true.

## Conflicts
- e's inclusion depends on cross_city_move and normally_remote, but exceptions exist.
- y is added when normally_remote is true, even without explicit evidence.

