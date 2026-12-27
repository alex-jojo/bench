---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Check the following facts:
- Always add section "b" (Onboarding contact)
- Add section "e" (Relocation support) only when support_requested is true
- Add section "f" (Remote access) when normally_remote is true
- Add section "d" (Equipment handover) if company_equipment is true
- Add section "c" (Training schedule) if cohort_training is true
- Always add section "x" (Referral award)
- Do not add section "y" (Anniversary benefit) unless explicitly required by policy

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five facts from the work order
2. Apply the above rules to select required sections
3. Use add_section() for each applicable catalog ID
4. Submit when all required sections are added exactly once
