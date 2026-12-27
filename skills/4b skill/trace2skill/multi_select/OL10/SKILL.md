---
name: ol10-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Check each fact against the catalog:
- If cohort_training is true, add 'c' (Training schedule)
- If company_equipment is true, add 'd' (Equipment handover)
- If cross_city_move is true or support_requested is true, add 'e' (Relocation support)
- If normally_remote is true, add 'f' (Remote access)
- Always add 'b' (Onboarding contact)
- Do not add 'x' (Referral award) or 'y' (Anniversary benefit) unless explicitly requested

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify each fact in the work order
2. Apply the above rules to select sections
3. Use add_section() for each required ID
4. Submit only when all required IDs are added exactly once
5. Check that no extra sections (x, y) are added
