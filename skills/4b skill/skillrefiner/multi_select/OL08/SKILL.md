---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- When cross_city_move is true, add a (Appointment) and b (Onboarding contact).
- When normally_remote is true, add a (Appointment) and f (Remote access).
- When cohort_training is true, add c (Training schedule).
- When company_equipment is true, add d (Equipment handover).
- When support_requested is true, add e (Relocation support).

## Key Observations
- OL08/R06: e added despite support_requested false, suggesting e is required when cross_city_move is true.
- OL08/R14: cross_city_move true and support_requested true, but e not added, indicating e depends on support_requested.
- OL08/R10: e added when support_requested true, aligning with policy.
- OL08/R12: cross_city_move true, e not added when support_requested false, suggesting e depends on support_requested.

## Conflicts
- OL08/R06 and R14 contradict e's dependency on cross_city_move vs support_requested.
- Resolved by prioritizing support_requested as the primary condition for e.

## Confidence
0.8