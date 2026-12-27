---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Map facts to sections:
- cohort_training = true → add "c" (Training schedule)
- company_equipment = true → add "d" (Equipment handover)
- cross_city_move = true → add "e" (Relocation support)
- support_requested = true → add "e" (Relocation support)
- normally_remote = true → add "f" (Remote access)

Always add: "a" (Appointment), "c" (Training schedule), "f" (Remote access), "x" (Referral award)

Exclude "x" and "y" unless explicitly required by policy. Section "y" (Referral award) applies only if the employee is part of a referral program (fact: referral_program: true).

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify each fact in the work order
2. For each true fact, add corresponding section (c, d, e, f)
3. Validate draft contains exactly required sections
4. Use add_section(tool) for each required ID
5. Submit when all required IDs are added once
6. Reject any section not explicitly required by facts
