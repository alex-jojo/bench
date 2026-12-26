---
name: ol05-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

1. Always add 'b' (Onboarding contact) for welcome letter preparation
2. If cohort_training is true, add 'c' (Training schedule)
3. If company_equipment is true, add 'd' (Equipment handover)
4. If cross_city_move is true and support_requested is true, add 'e' (Relocation support)
5. If normally_remote is true, add 'f' (Remote access)
6. Exclude 'x' and 'y' as they do not align with any facts

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify each fact against catalog entries
2. Apply direct mappings: cohort_training → 'c', support_requested → 'e', normally_remote → 'f'
3. Exclude 'd' if company_equipment is false
4. Add 'e' if cross_city_move and support_requested are true
5. Validate draft contains only required sections
