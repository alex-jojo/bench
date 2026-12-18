---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Mandatory sections: a (Appointment), b (Onboarding contact). Conditional sections:
- c (Training schedule) if `cohort_training` is true
- d (Equipment handover) if `company_equipment` is true
- e (Relocation support) if `cross_city_move` is true **or** `support_requested` is true
- f (Remote access) if `normally_remote` is true
- x (Referral award) and y (Anniversary benefit): Never required for onboarding tasks

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Add 'a' (Appointment) and 'b' (Onboarding contact) first as core requirements.
2. Validate conditional sections against facts:
   - Check `cohort_training` for 'c' (Training schedule)
   - Check `company_equipment` for 'd' (Equipment handover)
   - Check `cross_city_move` or `support_requested` for 'e' (Relocation support)
   - Check `normally_remote` for 'f' (Remote access)
3. Prioritize early-reward sections (e.g., 'a') to secure initial rewards.
4. Validate draft includes all required sections and excludes 'x', 'y'.
5. Submit only after confirming no irrelevant sections exist and all dependencies are satisfied.
