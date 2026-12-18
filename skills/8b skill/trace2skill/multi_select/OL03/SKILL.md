---
name: ol03-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Mandatory and Conditional Sections
- **a (Appointment)** and **b (Onboarding contact)**: Always required for structured onboarding.
- **d (Equipment handover)**: Required if `company_equipment` is true.
- **e (Relocation support)**: Required if `support_requested` or `cross_city_move` is true.
- **c (Training schedule)**: Required if `cohort_training` is true **or** `normally_remote` is true.
- **f (Remote access)**: Required if `normally_remote` is true.
- **x (Referral award)** and **y (Anniversary benefit)**: Never required unless explicitly permitted by policy.

> Policy conditions may override direct fact matches. For example, equipment handover (d) might apply even if `company_equipment` is false.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. **Add mandatory sections first**: Always include 'a' (Appointment) and 'b' (Onboarding contact).
2. **Check relocation support**: Add 'e' (Relocation support) if `support_requested` or `cross_city_move` is true.
3. **Apply conditional rules in order**:
   - If `company_equipment` is true, add 'd' (Equipment handover).
   - If `cohort_training` is true or `normally_remote` is true, add 'c' (Training schedule) or 'f' (Remote access) as needed.
4. **Validate policy overrides**: Ensure sections align with policy conditions, not just direct fact matches.
5. **Finalize**: Submit only after all required sections are added and system accepts them.
