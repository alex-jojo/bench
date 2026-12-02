---
name: multi-select-ol01-r16
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Mandatory Sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, delegating mandatory sections to a reusable skill.

## When to Use
- When generating an onboarding letter for an employee with known attributes
- After verifying mandatory sections are included via the position-start-date-contact-details skill

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address
- `normally_remote` flag
- `support_requested` flag
- `company_equipment` flag
- `cross_city_move` flag

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always | provides: Position & Start Date, Contact Details]
2. If `support_requested` is true, include Section "d" (Handover Method and Date)
3. If `normally_remote` is true, include Section "f" (Access Slot)
4. If `cohort_training` is true, include Section "c" (Training)
5. If `cross_city_move` is true, include Section "e" (Relocation Support)

## Verification
- Confirm sections "a" and "b" are included via the position-start-date-contact-details skill
- Validate conditional sections "c", "d", and "e" are included based on attribute values
- Ensure field values match reference data exactly

## Constraints / Guardrails
- Always delegate mandatory sections to position-start-date-contact-details
- Conditional sections must be included only when their respective attributes are true
- Field values must match reference data exactly
- Do not modify the position-start-date-contact-details skill or its output

## Output
- A completed onboarding letter with mandatory sections "a" and "b" from position-start-date-contact-details
- Conditional sections "c", "d", and "e" included based on employee attributes
