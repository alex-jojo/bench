---
name: ol06-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

Check each fact:
- If cross_city_move is true, add 'Relocation support' (e)
- If normally_remote is true, add 'Remote access' (f)
- If company_equipment is true, add 'Equipment handover' (d)
- If support_requested is true, add 'Relocation support' (e)
- If cohort_training is true, add 'Training schedule' (c)
Do not add 'Appointment' (a), 'Referral award' (x), or 'Anniversary benefit' (y) unless explicitly required by policy

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Verify each fact's truth value
2. Apply sections based on the above applicability rules
3. Reject any section not explicitly required by the facts
4. Only include 'Onboarding contact' (b) if no other section is required
