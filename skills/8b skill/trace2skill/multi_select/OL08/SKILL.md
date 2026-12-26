---
name: ol08-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Mandatory Sections
- **b** (Onboarding contact): Always required.
- **y** (Anniversary benefit): Always required.

### Conditional Sections
- **c** (Training schedule): Required if `cohort_training` is true.
- **d** (Equipment handover): Required if `company_equipment` is true.
- **e** (Relocation support): Required if `support_requested` is true.
- **f** (Remote access): Required if `normally_remote` is true.
- **a** (Appointment): Required if `normally_remote` is true.

### Notes
- **x** (Referral award): Never required under any policy condition.
- Sections **d** and **f** may require policy clarification if facts conflict. Always verify conditions before adding sections.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

### Applicability Checks
1. Check the five facts: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, and `normally_remote`.
2. Use the Applicability rules table to determine required sections.
3. Always add sections **b** and **y**.
4. Add **c** if `cohort_training` is true, **d** if `company_equipment` is true, **e** only if `support_requested` is true, **f** if `normally_remote` is true, and **a** if `normally_remote` is true.
5. Verify all conditions match facts before submission.
