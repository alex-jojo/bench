---
name: ol07-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

- **Onboarding contact (b)**: Always apply.
- **Training schedule (c)**: Add if cohort_training is true or if cohort_training is false but support_requested is true.
- **Equipment handover (d)**: Add if company_equipment is true.
- **Relocation support (e)**: Add if cross_city_move is true or support_requested is true.
- **Remote access (f)**: Add if normally_remote is true.
- **Appointment (a)**: Add if cohort_training is true.
- **Referral award (x)** and **Anniversary benefit (y)**: Not applicable unless explicitly requested.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify cohort_training, company_equipment, cross_city_move, support_requested, and normally_remote.
2. Add section b (Onboarding contact) always.
3. Add section c (Training schedule) if cohort_training is true or if cohort_training is false but support_requested is true.
4. Add section d (Equipment handover) if company_equipment is true.
5. Add section e (Relocation support) if cross_city_move or support_requested is true.
6. Add section f (Remote access) if normally_remote is true.
7. Avoid adding sections x and y unless explicitly requested in the task.
8. Submit when all required sections are included.
