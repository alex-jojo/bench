---
name: ol11-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

- **Appointment (a)**: Required if `cross_city_move` or `normally_remote` is true
- **Onboarding contact (b)**: Always required as a baseline
- **Training schedule (c)**: Always required
- **Equipment handover (d)**: Required if `company_equipment` is true
- **Relocation support (e)**: Required if `support_requested` is true or `cross_city_move` is true
- **Remote access (f)**: Required if `normally_remote` is true
- **Referral award (x)** and **Anniversary benefit (y)**: Do not add unless explicitly required by policy

## Procedure

Read the current task, apply the applicability rules in the Applicability rules section, and use the available tools to finish.

### Applicability checklist
1. **Baseline**: Always add section c (Training schedule)
2. **Cross-city move**: If true, add section a (Appointment)
3. **Remote work**: If true, add section b (Onboarding contact) and f (Remote access)
4. **Relocation support**: If `support_requested` is true, add section e (Relocation support)
5. **Verify**: Ensure all sections align with the five facts before finalizing
