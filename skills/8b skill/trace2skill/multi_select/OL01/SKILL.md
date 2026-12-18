---
name: ol01-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Mandatory and Conditional Rules
- **Always include sections a (Appointment) and b (Onboarding contact)** as foundational sections.
- **Section c (Training schedule)** is required if `cohort_training` = true.
- **Section d (Equipment handover)** is required if `company_equipment` = true.
- **Section e (Relocation support)** is required if `support_requested` = true OR `cross_city_move` = true.
- **Section f (Remote access)** is required if `normally_remote` = true.
- **Section x (Referral award)** is required if `cross_city_move` = true.
- **Sections x and y** are never required unless explicitly stated in the task description.

Always verify these conditions against the five facts before adding sections.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Add **mandatory sections a (Appointment) and b (Onboarding contact)** first.
2. Check `support_requested` or `cross_city_move`: add **e (Relocation support)** if true.
3. Verify `company_equipment`: add **d (Equipment handover)** if true.
4. Confirm `normally_remote`: add **f (Remote access)** if true.
5. Check `cross_city_move`: add **x (Referral award)** if true.
6. Ensure all additions align with policy-defined triggers, not direct fact matches.
7. Validate no section is added without explicit conditions met.
