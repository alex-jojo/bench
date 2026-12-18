---
name: onboarding-cross-city-relocation
description: |
  Selects onboarding sections for cross-city relocations with support requests, delegating appointment requirements to a specialized skill
---

# Onboarding Section Selection for Cross-City Relocation

## Purpose
Determines required onboarding sections for cross-city relocations with support requests, delegating appointment management to the appointment-required skill.

## When to Use
When `cross_city_move = true` and `support_requested = true`.

## Inputs / Expected Context
- Employee attributes: `cross_city_move`, `support_requested`, `company_equipment`, `cohort_training`, `normally_remote`

## Workflow
[reuse skill: appointment-required | when: cross_city_move = true and support_requested = true | provides: mandatory appointment]
1. Add section "c" (Training schedule) regardless of `cohort_training` status
2. Add section "f" (Remote access) if `company_equipment = true`
3. Add sections "x" (Referral award) and "y" (Anniversary benefit) as provisional benefits
4. Verify all sections are added through reuse references and direct rules

## Verification
Confirm section "a" (Appointment) is present via the reused skill and other sections match observed patterns.

## Constraints / Guardrails
- Must follow the mandatory appointment requirement through the shared skill
- Relocation benefits (x, y) remain provisional until policy validation
- Training schedule (c) is always required in this scenario

## Output
Onboarding draft containing sections a (via reuse), c, f (conditional), x, and y
