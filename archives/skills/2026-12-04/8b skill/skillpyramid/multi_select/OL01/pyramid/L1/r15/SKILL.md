---
name: multi-select-ol01-r15
description: |
  Manages onboarding letter section inclusion with mandatory base sections and conditional additions
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, using a reusable base for mandatory sections.

## When to Use
- When generating an onboarding letter for any employee
- As a rule engine for section inclusion decisions

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, cross_city_move, support_requested, normally_remote
- Reference data for all sections including conditional ones

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always | provides: Position & Start Date, Contact Details]
2. If `cohort_training` is true, include Section "c" (Training Details)
3. If `cross_city_move` is true and `support_requested` is true, include Section "d" (Relocation Support)
4. If `company_equipment` is true, include Section "e" (Equipment Details)
5. If `normally_remote` is true, include Section "f" (Remote Work Guidelines)
6. Final verification of all included sections

## Verification
- Confirm mandatory sections "a" and "b" are provided by the reused skill
- Validate conditional sections are included/excluded based on attribute values
- Ensure all sections contain correct field values from reference data

## Constraints / Guardrails
- Must use the position-start-date-contact-details skill for base sections
- Conditional sections follow exact attribute dependencies
- Cannot modify reused sections or override their content
- All sections must match reference data exactly

## Output
- A completed onboarding letter with mandatory sections and appropriate conditional sections
