---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Always include sections a (Appointment) and b (Onboarding contact).

Section c (Training schedule) is required when cohort_training is true.
Section d (Equipment handover) is required when company_equipment is true.
Section e (Relocation support) is required if support_requested is true OR cross_city_move is true.
Section f (Remote access) is required only if normally_remote is true.
Sections x (Referral award) and y (Anniversary benefit) are never required.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Applicability checklist
1. **Mandatory sections**: Always add a (Appointment) and b (Onboarding contact).
2. **Conditional sections**: 
   - Add c (Training schedule) if `cohort_training` is true.
   - Add d (Equipment handover) if `company_equipment` is true.
   - Add e (Relocation support) if `support_requested` is true OR `cross_city_move` is true.
   - Add f (Remote access) only if `normally_remote` is true.
3. Verify all additions against the five facts. Do not add sections for unmentioned conditions like referrals or anniversary benefits.
