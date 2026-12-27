---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Section Rules
- If cross_city_move is true, add section e (Relocation support) and b (Onboarding contact)
- If normally_remote is true, add section a (Appointment) and f (Remote access)
- Always add section a (Appointment) for welcome letter preparation
- If company_equipment is true, add section d (Equipment handover)
- If cohort_training is true, add section c (Training schedule)
- If support_requested is true, add section e (Relocation support)
- Section x (Referral award) is added only if cross_city_move is false and normally_remote is true
- Section y (Anniversary benefit) is added only if employee has been with company >12 months

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check cross_city_move: if true, add e and b
2. Check normally_remote: if true, add a and f
3. Check cohort_training: if true, add c
4. Check support_requested: if true, add e
5. Check company_equipment: if true, add d
6. Avoid adding x (Referral award) unless cross_city_move is false and normally_remote is true
7. Only add y (Anniversary benefit) if employee has been with company >12 months
