---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- If cross_city_move is true, add section a (Appointment) and b (Onboarding contact).
- If cohort_training is true, add section c (Training schedule).
- If company_equipment is true, add section d (Equipment handover).
- If normally_remote is true, add section f (Remote access).
- If cross_city_move is true, add section e (Relocation support).

## Key Observations
- Trace OL06/R05: cross_city_move is true but e is not added, suggesting possible policy exceptions.
- Trace OL06/R11: cross_city_move is true and e is added despite support_requested being false, indicating e is required when cross_city_move is true.
- Trace OL06/R03: x and y are added without direct fact linkage, indicating untested possibilities.

## Conflicts
- e is required when cross_city_move is true, but some traces show it is not added. This is resolved by prioritizing cross_city_move as the primary condition for e.
