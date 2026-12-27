---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact to Section Mapping
- cohort_training: true → add section "c" (Training schedule)
- company_equipment: true → add section "d" (Equipment handover)
- cross_city_move: true and support_requested: true → add section "e" (Relocation support)
- support_requested: true → add section "e" (Relocation support)
- normally_remote: true → add section "f" (Remote access)
- Always add section "a" (Appointment) and "b" (Onboarding contact)
- Do not add sections "x" or "y" unless explicitly required by the facts

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check each of the five facts in the work order
2. Apply the Fact to Section Mapping above to determine required sections
3. Add sections to draft only if their fact condition is explicitly true
4. Avoid adding sections not directly related to the facts
5. Submit only when all required sections are included exactly once
