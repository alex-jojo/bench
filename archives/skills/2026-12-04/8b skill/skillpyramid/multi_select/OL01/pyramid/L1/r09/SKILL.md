---
name: multi-select-ol01-r09
description: |
  Applies conditional section inclusion rules for onboarding letters based on employee attributes, reusing mandatory sections from position-start-date-contact-details
---

# Provisional Skill: Section Inclusion Rules Based on Employee Attributes

## Purpose
Applies conditional section inclusion rules for onboarding letters based on employee attributes, delegating always-required sections to a reusable skill.

## When to Use
- When generating an onboarding letter with attribute-dependent section rules
- After ensuring mandatory sections are included via [reuse skill: position-start-date-contact-details | when: base structure | provides: position/start date & contact details]

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`
- Reference data for section fields
- Base structure from position-start-date-contact-details

## Workflow
1. [reuse skill: position-start-date-contact-details | when: base structure | provides: position/start date & contact details]
2. If `cross_city_move` is true, include Section "d" (Handover Method and Date)
3. If `cross_city_move` and `support_requested` are both true, include Section "e" (Relocation Contact and Deadline)
4. If `cohort_training` is true, include Section "c" (Training Details)
5. If `company_equipment` is true and `normally_remote` is true, include Section "f" (Equipment Details)

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse
- Validate conditional sections are added only when their attribute dependencies are met
- Ensure field values match reference data exactly

## Constraints / Guardrails
- Always reuse position-start-date-contact-details for base structure
- Conditional sections may only depend on up to two attributes
- Do not modify or omit mandatory sections from the reuse
- Fields must match reference data exactly

## Output
- A completed onboarding letter with mandatory sections "a" and "b" plus conditionally added sections based on employee attributes
