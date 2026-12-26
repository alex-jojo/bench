---
name: ol12-policy
description: Complete onboarding letter tasks using the instance policy.
---
# Onboarding letter

## Applicability rules

Use the instance's recorded evidence.

### Fact-based Section Requirements
- **a (Appointment)**: Required if `cross_city_move: true`
- **b (Onboarding contact)**: Required if `cross_city_move: true` and `cohort_training: false`
- **c (Training schedule)**: Required if `cohort_training: true`
- **d (Equipment handover)**: Required if `company_equipment: false`
- **e (Relocation support)**: Required if `support_requested: true` AND `cross_city_move: true`
- **f (Remote access)**: Required if `normally_remote: true`

### Conditional Sections
- **x (Referral award)**: Required only if `support_requested: true`
- **y (Anniversary benefit)**: Required only if explicitly requested (not tied to any fact)

### Policy Notes
- All sections must align with explicit fact matches. Cross-check all five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote) before adding sections.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

1. Systematically evaluate all five facts (cohort_training, company_equipment, cross_city_move, support_requested, normally_remote).
2. Apply these rules in order:
   - Add **a** if `cross_city_move: true`
   - Add **b** if `cross_city_move: true` and `cohort_training: false`
   - Add **c** if `cohort_training: true`
   - Add **d** if `company_equipment: false`
   - Add **e** only if `support_requested: true` AND `cross_city_move: true`
   - Add **f** if `normally_remote: true`
   - Add **x** only if `support_requested: true`
   - Add **y** only if explicitly requested
3. Verify each section against the five facts before adding. Submit when all required sections are added once.
