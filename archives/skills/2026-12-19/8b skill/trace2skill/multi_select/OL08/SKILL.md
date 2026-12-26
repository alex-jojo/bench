---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Always add:
- a (Appointment)
- b (Onboarding contact)
- d (Equipment handover)

Conditionally add:
- c (Training schedule) if cohort_training is true
- e (Relocation support) if support_requested is true and cross_city_move is true
- f (Remote access) if normally_remote is true

Never add sections x (Referral award) or y (Anniversary benefit) under any conditions. Validate selections against the five facts before finalizing.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. List all five facts from the work order
2. Cross-check each fact against the applicability rules
3. Add sections a, b, d automatically
4. Add conditional sections (c, e, f) only when their facts are explicitly true
5. Reject any section not tied to the five facts (e.g., x, y)
6. Submit only when all required sections are included and validated

## Validation checklist:
- Confirm a, b, d are always present
- Ensure e is added only when support_requested and cross_city_move are both true
- Verify no x/y sections are included
