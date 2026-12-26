---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-to-section mappings
- If cohort_training is true, add section c (Training schedule)
- If company_equipment is true, add section d (Equipment handover)
- If support_requested is true AND cross_city_move is true, add section e (Relocation support)
- If normally_remote is true, add section f (Remote access)
- Always add section b (Onboarding contact) for all cases

### Conditional rules
- Do not add sections x (Referral award) or y (Anniversary benefit) without explicit fact evidence

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify cohort_training: if true, add section c
2. Verify company_equipment: if true, add section d
3. Verify support_requested and cross_city_move: if both true, add section e
4. Verify normally_remote: if true, add section f
5. Always add section b (Onboarding contact)
6. Reject all other sections not explicitly required by the five facts (e.g., x, y, b without cross_city_move)
