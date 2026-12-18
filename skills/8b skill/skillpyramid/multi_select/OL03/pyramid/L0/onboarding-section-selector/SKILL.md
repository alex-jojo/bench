---
name: onboarding-section-selector
description: |
  Determines required onboarding sections based on employee attributes and policy rules, reusing the mandatory appointment section
---

# Onboarding Section Selector

## Purpose
Identifies required onboarding sections based on employee attributes and policy rules, ensuring consistent application of conditional logic

## When to Use
When configuring onboarding sections for new hires with known attributes

## Inputs / Expected Context
- `cohort_training` (boolean)
- `company_equipment` (boolean)
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)

## Workflow
[reuse skill: appointment-requirement | when: always | provides: mandatory appointment section]
Add section "b" (Onboarding contact) when cross_city_move or support_requested is true
Add section "c" (Training schedule) when cohort_training is true
Add section "d" (Equipment handover) when company_equipment is true
Add section "e" (Relocation support) when support_requested is true
Add section "f" (Remote access) when normally_remote is true

## Verification
Confirm presence of section 'a' via appointment-requirement and conditional sections based on input values

## Constraints / Guardrails
- Must include mandatory 'a' section through reuse reference
- Conditional sections depend on specific attribute values
- Cannot include sections not explicitly mandated by policy

## Output
Onboarding draft containing mandatory appointment section 'a' and conditionally added sections 'b', 'c', 'd', 'e', and 'f' based on employee attributes
