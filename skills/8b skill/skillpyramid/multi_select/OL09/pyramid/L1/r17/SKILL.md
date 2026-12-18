---
name: multi-select-ol09-r17
description: |
  Skill for selecting onboarding sections based on employee attributes
---

# Multi-Select Onboarding Sections

## Purpose
Determines required onboarding sections based on employee attributes like relocation needs and equipment provision.

## When to Use
When configuring onboarding work orders with specific employee characteristics.

## Inputs / Expected Context
- `support_requested` (boolean): Indicates if relocation support is needed
- `company_equipment` (boolean): Indicates if company-provided equipment is issued
- `cohort_training` (boolean): Indicates if cohort training is required
- `normally_remote` (boolean): Indicates if the employee works remotely
- `cross_city_move` (boolean): Indicates if the employee is moving cities

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
When `support_requested` is true, add section **e ("Relocation support")**.  
When `company_equipment` is true, add section **d ("Equipment handover")**.  
If `cohort_training` is true, add section **c ("Training schedule")**.  
If `normally_remote` is true, add section **f ("Remote access")**.  
Do not add sections **x ("Referral award")** or **y ("Anniversary benefit")** as they are unrelated to the facts.

## Verification
Confirm section "a" is included via the reused skill and other sections are added based on attribute values.

## Constraints / Guardrails
- Must follow the exact policy conditions for each section
- Cannot add sections unrelated to the facts
- Must always include the mandatory appointment through reuse

## Output
Onboarding work order with required sections based on employee attributes
