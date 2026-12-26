---
name: ol04-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-to-section mapping
- If `cohort_training` is true, add section 'c' (Training schedule)
- If `company_equipment` is true, add section 'd' (Equipment handover)
- If `cross_city_move` is true, add section 'e' (Relocation support)
- If `support_requested` is true, add section 'e' (Relocation support)
- If `normally_remote` is true, add section 'f' (Remote access)
- Always include 'a' (Appointment) and 'y' (Anniversary benefit)
- Only add 'x' (Referral award) if `support_requested` is true

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Check each fact's truth value sequentially
2. Apply policy rules over literal fact matches
3. Add sections one at a time using add_section()
4. Verify each addition receives a reward before proceeding
5. Avoid duplicates or missing sections
6. Always include 'a' (Appointment) and 'y' (Anniversary benefit)
7. Use tools based on policy, not fact matches
8. Submit only when all required sections are correctly added according to policy
