# Complete skill directory

## File SKILL.md

---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Always add:
- a (Appointment)
- b (Onboarding contact)

Conditionally add:
- e (Relocation support) if `support_requested` is true OR (`cross_city_move` is true AND `support_requested` is false)
- d (Equipment handover) if `company_equipment` is true OR `cross_city_move` is true
- c (Training schedule) if `cohort_training` is true
- f (Remote access) if `normally_remote` is true
- x (Referral award) if `cross_city_move` is true AND `support_requested` is false OR `normally_remote` is true
- y (Anniversary benefit) if `support_requested` is false

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Add universal sections a and b
2. Check `support_requested`: add e if true
3. Check `cross_city_move` and `support_requested`: add x if cross_city_move is true and support_requested is false
4. Check `normally_remote`: add f and x if normally_remote is true
5. Check `company_equipment`: add d if true
6. Check `cohort_training`: add c if true
7. Refer to [references/applicability-evidence.md](references/applicability-evidence.md) for relocation-specific rules


## File references/applicability-evidence.md

## Relocation Without Support
When `cross_city_move` is true and `support_requested` is false, add 'a', 'x', and 'y'. 'd' is optional based on `company_equipment`.

