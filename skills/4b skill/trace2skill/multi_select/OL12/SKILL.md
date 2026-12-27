---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Section a (Appointment) is always required.
Section b (Onboarding contact) is always added.
Section c (Training schedule) applies when cohort_training is true.
Section d (Equipment handover) applies when company_equipment is true.
Section e (Relocation support) applies when cross_city_move is true or support_requested is true.
Section x (Referral award) applies when support_requested is true.
Section y (Anniversary benefit) applies when normally_remote is true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five facts from the work order.
2. Apply the above rules to determine required sections.
3. Use add_section for each required ID exactly once.
4. Submit when all required sections are included exactly once.
