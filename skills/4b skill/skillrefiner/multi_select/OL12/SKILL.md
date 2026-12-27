---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **a (Appointment)**: Always added when the employee is new (implied by start date).
- **d (Equipment handover)**: Always added regardless of company_equipment.
- **e (Relocation support)**: Added if cross_city_move is true and support_requested is false.
- **c (Training schedule)**: Added if cohort_training is false.
- **f (Remote access)**: Added if normally_remote is true.
- **b (Onboarding contact)**: Added if cross_city_move is true.

## Key Observations
- OL12/R06: 'e' included despite support_requested being true, suggesting policy allows exceptions.
- OL12/R15: 'd' added even when company_equipment is false, confirming always required.
- OL12/R09: 'b' untested when cross_city_move is false, indicating conditional dependency.
- OL12/R20: 'e' untested when cross_city_move is true and support_requested is false, aligning with policy.

## Notes
- 'x' (Referral award) and 'y' (Anniversary benefit) are untested and not tied to any fact.
- 'c' (Training schedule) is excluded when cohort_training is true, per OL12/R04.