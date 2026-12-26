---
name: ol02-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-to-section mappings
- **a (Appointment)**: Always add based on policy
- **d (Equipment handover)**: Always add
- **x (Referral award)**: Always add
- **y (Anniversary benefit)**: Always add
- **c (Training schedule)**: Add if cohort_training is true
- **e (Relocation support)**: Add if cross_city_move is true OR support_requested is true
- **f (Remote access)**: Add if normally_remote is true
- **b (Onboarding contact)**: Add if no other rules apply

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Start with 'Appointment' (a) and 'Onboarding contact' (b) first.
2. Check cohort_training to decide on 'Training schedule' (c).
3. If company_equipment is true, add 'Equipment handover' (d).
4. If support_requested is true, add 'Relocation support' (e).
5. If normally_remote is true, add 'Remote access' (f).
6. Use reward feedback (1 point per added section) to validate section selections.
7. Submit when all required sections are included exactly once.
