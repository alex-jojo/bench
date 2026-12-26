---
name: ol09-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Apply these fixed policy rules:
- **a** (Appointment): Always required
- **b** (Onboarding contact): Always required
- **c** (Training schedule): Required if `cohort_training` is true
- **d** (Equipment handover): Required if `company_equipment` is true
- **e** (Relocation support): Required if `support_requested` is true OR `cross_city_move` is true
- **f** (Remote access): Required if `normally_remote` is true
- **x** (Referral award): Never required
- **y** (Anniversary benefit): Never required unless explicitly stated in initial.request

## Procedure

Read the current task, apply the policy, and use the available tools to finish.


1. Verify each of the five facts in the work order
2. For each fact matching a condition in the applicability rules, call add_section with the corresponding ID
3. Check each catalog entry against the five facts independently
4. Avoid adding sections without explicit policy or fact-based justification (e.g., no anniversary data → exclude y)
5. Prioritize sections where facts explicitly trigger inclusion (e.g., company_equipment → d, normally_remote → f)
6. Reject sections where no fact matches the policy requirements
7. Cross-reference section names with the five facts in the work order
8. Check reference material for exact applicability conditions
9. Double-check that all required sections are included before submission
