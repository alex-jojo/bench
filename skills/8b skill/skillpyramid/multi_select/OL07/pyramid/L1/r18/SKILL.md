---
name: onboarding-cross-city-relocation
description: |
  Selects onboarding sections for cross-city relocations with mandatory appointment via appointment-required skill
---

# Onboarding Section Selection for Cross-City Relocation

## Purpose
Determines required onboarding sections for employees relocating across cities with support requests.

## When to Use
When `cross_city_move = true` and `support_requested = true`.

## Inputs / Expected Context
- Employee attributes: `cross_city_move`, `support_requested`, `company_equipment`, `normally_remote`, `cohort_training`
- Onboarding workflow draft

## Workflow
[reuse skill: appointment-required | when: cross_city_move = true and support_requested = true | provides: mandatory appointment (a)]
1. Add section "c" (Training schedule) if `cohort_training = true`
2. Add section "x" (Referral award) if `company_equipment = true`
3. Add section "y" (Anniversary benefit) if `normally_remote = true`

## Verification
Confirm section "a" is added via appointment-required skill and sections "c", "x", and "y" are included based on attribute values.

## Constraints / Guardrails
- Must use appointment-required skill for mandatory appointments
- Conditional sections depend on specific attribute values
- No direct inclusion of relocation support section "e"

## Output
Onboarding draft with mandatory appointment (a) and conditional sections c/x/y based on employee attributes
