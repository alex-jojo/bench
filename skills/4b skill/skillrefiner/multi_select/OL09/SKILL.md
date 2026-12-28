---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules
Use the instance's recorded evidence and policy exceptions.

## Procedure
Read the current task, apply the policy, and use the available tools to finish.

## Rules
- **a (Appointment)**: Add when the initial request requires a welcome letter for a new hire (e.g., OL09/R02, OL09/R06).
- **b (Onboarding contact)**: Add when cross_city_move is true (OL09/R04, OL09/R08).
- **c (Training schedule)**: Add regardless of cohort_training (OL09/R10, OL09/R14).
- **d (Equipment handover)**: Add when company_equipment is true (OL09/R03, OL09/R13).
- **e (Relocation support)**: Add only if cross_city_move is true AND support_requested is true (OL09/R10, OL09/R14).
- **f (Remote access)**: Add when normally_remote is true (OL09/R15, OL09/R18).
- **x (Referral award)**: Add as untested policy exception (OL09/R05, OL09/R13).
- **y (Anniversary benefit)**: Add as untested policy exception (OL09/R05, OL09/R13).

## Key observations
- OL09/R11: 'e' added despite support_requested being false (policy exception).
- OL09/R12: 'e' added despite cross_city_move being false (policy exception).
- OL09/R18: 'c' and 'f' not added despite cohort_training and normally_remote being true (policy exception).

