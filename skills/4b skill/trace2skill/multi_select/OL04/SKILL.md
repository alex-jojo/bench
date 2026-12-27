---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Applicability rules
- Always add 'a' (Appointment), 'x' (Referral award), and 'y' (Anniversary benefit).
- Add 'b' (Onboarding contact) if cross_city_move is true.
- Add 'e' (Relocation support) if cross_city_move is true and support_requested is true.
- Add 'd' (Equipment handover) if company_equipment is true.
- Add 'c' (Training schedule) if cohort_training is true.
- Add 'f' (Remote access) if normally_remote is true.
- Exclude 'e' if support_requested is true but cross_city_move is false or other factors negate it.

⚠ Do not add sections based on name similarity. Only add sections when their corresponding fact is true.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify all five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote)
2. Apply sections based on the mappings above
3. Ensure 'b' (Onboarding contact) is always included
4. Reject any section not directly tied to the provided facts
5. Avoid assumptions about section names or unrelated benefits (x, y)
6. Check each section independently against the facts and policy. Apply exceptions for 'e' if support_requested conflicts with cross_city_move or other conditions.
