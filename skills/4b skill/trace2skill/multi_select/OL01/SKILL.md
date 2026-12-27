---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Always add:
- **b** (Onboarding contact)
- **d** (Equipment handover)
- **x** (Referral award)

Conditional additions:
- **c** (Training schedule) if cohort_training is true
- **e** (Relocation support) if support_requested is true
- **f** (Remote access) if normally_remote is true or cross_city_move is true

Avoid adding:
- **a** (Appointment) unless explicitly required
- **y** (Anniversary benefit) unless explicitly required

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify each fact's value (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Map facts to required sections: cohort_training → c, company_equipment → d, support_requested → e, normally_remote → f
3. Always include section b (Onboarding contact), d (Equipment handover), and x (Referral award)
4. Avoid adding a/x/y unless explicitly required by the request
