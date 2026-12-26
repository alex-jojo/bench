---
name: multi-select-ol01-r07
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, delegating mandatory sections to a reusable skill.

## When to Use
- When generating an onboarding letter for any employee
- As a rule engine for conditional section inclusion

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address
- `cohort_training` boolean
- `cross_city_move` boolean
- `support_requested` boolean
- `normally_remote` boolean
- `company_equipment` boolean

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always | provides: mandatory sections a and b]
2. If `cohort_training` is true, include Section "c" (Training Details)
3. If both `cross_city_move` and `support_requested` are true, include Section "e" (Relocation Support)
4. If `normally_remote` is true, include Section "f" (Access Slot)
5. If `company_equipment` is true, include Section "d" (Company Equipment)

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse
- Validate conditional sections are present based on attribute values
- Ensure no duplicate or missing sections

## Constraints / Guardrails
- Always include sections "a" and "b" through reuse
- Conditional sections must follow exact attribute dependencies
- Do not modify the reusable skill "position-start-date-contact-details"
- Fields must match reference data exactly

## Output
- A completed onboarding letter with mandatory sections and conditionally required sections based on employee attributes
