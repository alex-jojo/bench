---
name: multi-select-ol01-r17
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Mandatory Sections Reused
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, reusing mandatory sections from `position-start-date-contact-details`.

## When to Use
- When generating an onboarding letter for any employee
- After reusing mandatory sections from `position-start-date-contact-details`

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address
- `cross_city_move` flag
- `support_requested` flag
- `company_equipment` flag

## Workflow
1. [reuse skill: position-start-date-contact-details | when: generating base letter | provides: position/start date and contact details]
2. If `cross_city_move` is true, include Section "d" (Handover Details)
3. If `support_requested` is true or `cross_city_move` is true, include Section "c" (Relocation Support)
4. If `company_equipment` is true, include Section "e" (Equipment Details)

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse
- Validate conditional sections are added based on attribute values
- Ensure no duplicate sections are included

## Constraints / Guardrails
- Always reuse `position-start-date-contact-details` for base sections
- Conditional sections must follow exact attribute rules
- Cannot modify mandatory sections from the reused skill

## Output
- A completed onboarding letter with mandatory sections "a" and "b" plus conditionally required sections based on employee attributes
