---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Use these exact conditions:
- **a (Appointment)**: Always required if cross_city_move or support_requested is true.
- **b (Onboarding contact)**: Always required.
- **c (Training schedule)**: Always required if cohort_training is true.
- **d (Equipment handover)**: Always required, regardless of company_equipment.
- **e (Relocation support)**: Apply if support_requested is true **or** cross_city_move is true.
- **f (Remote access)**: Apply if normally_remote is true.
- **x (Referral award)** and **y (Anniversary benefit)**: Never add for onboarding tasks.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Section Selection Process
1. **Fact Verification**: Explicitly check all five facts (cohort_training, company_equipment, support_requested, cross_city_move, normally_remote).
2. **Mandatory Sections**: Add 'a' if cross_city_move or support_requested is true. Add 'b' always. Add 'd' always.
3. **Conditional Sections**: Add 'c' if cohort_training = true. Add 'e' if support_requested = true **or** cross_city_move = true. Add 'f' if normally_remote = true.
4. **Prohibited Sections**: Never add 'x' or 'y'.
5. **Validation**: Cross-check all added sections against the five facts to ensure dependencies are explicitly met.
