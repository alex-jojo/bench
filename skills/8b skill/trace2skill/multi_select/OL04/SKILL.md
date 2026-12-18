---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Use this table to determine required sections:

| Section | Required When |
|---------|--------------|
| a (Appointment) | Always required |
| b (Onboarding contact) | Always required |
| c (Training schedule) | cohort_training is true |
| d (Equipment handover) | company_equipment is true |
| e (Relocation support) | cross_city_move is true (overrides support_requested=false) |
| f (Remote access) | normally_remote is true |
| x (Referral award) | support_requested is true AND cross_city_move is true |
| y (Anniversary benefit) | normally_remote is true AND company_equipment is false |

Never add sections x or y unless their specific conditions are explicitly met.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Always add sections **a** (Appointment) and **b** (Onboarding contact) first
2. Verify the five facts from the work order
3. Add **c** (Training schedule) if `cohort_training` is true
4. Add **d** (Equipment handover) if `company_equipment` is true
5. Add **e** (Relocation support) if `cross_city_move` is true (regardless of `support_requested`)
6. Add **f** (Remote access) if `normally_remote` is true
7. Add **x** (Referral award) only if `support_requested` and `cross_city_move` are both true
8. Add **y** (Anniversary benefit) only if `normally_remote` is true and `company_equipment` is false
9. Validate no irrelevant sections are included
