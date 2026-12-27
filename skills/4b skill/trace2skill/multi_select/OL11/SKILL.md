---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section rules
- 'c' (Training schedule): Add if cohort_training is true
- 'd' (Equipment handover): Add if company_equipment is true
- 'e' (Relocation support): Add if support_requested is true or cross_city_move is true
- 'f' (Remote access): Add if normally_remote is true
- 'a' (Appointment): Add only if explicitly requested
- 'x' (Referral award): Add only if explicitly required by policy
- 'y' (Anniversary benefit): Add only if normally_remote is true and support_requested is true (or employee is on anniversary, inferred from start date)

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Apply rules: add 'e' if support_requested/cross_city_move is true, add 'd' if company_equipment is true, add 'f' if normally_remote is true, add 'c' if cohort_training is true, and add 'a' only if explicitly requested
3. Use add_section for each required ID
4. Submit only when all required sections are added exactly once
5. Avoid adding sections without explicit policy linkage
