---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Each section applies based on these conditions:
- **a (Appointment)**: Always required
- **b (Onboarding contact)**: Always required
- **c (Training schedule)**: Required if cohort_training=true
- **d (Equipment handover)**: Required if company_equipment=true
- **e (Relocation support)**: Required if support_requested=true AND cross_city_move=true
- **f (Remote access)**: Required if normally_remote=true
- **x (Referral award)**: Never required
- **y (Anniversary benefit)**: Never required

## Procedure

1. Verify all five facts in the work order
2. Apply the applicability rules above to select sections
3. Add sections one at a time using add_section()
4. Never include sections not justified by the policy
5. Submit only when all required sections are added exactly once
