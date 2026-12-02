---
name: multi-select-ol03-r10
description: |
  Onboarding letter section inclusion rules with mandatory sections delegated to position-start-date-contact-info
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes while delegating mandatory sections to a shared skill

## When to Use
When generating an onboarding letter for an employee with specific attributes that determine section requirements

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- cohort_training (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- company_equipment (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: position-start-date-contact-info | when: generating onboarding letter | provides: position/start date and contact info]
1. If `cohort_training` is true, write Section "c" (Training Details) with session and date
2. If `cross_city_move` is true, write Section "b" (Contact Information) with name and email
3. If `support_requested` is true, write Section "d" (Relocation Support) with support type and details
4. If `company_equipment` is true, write Section "e" (Equipment) with item list and pickup instructions
5. If `normally_remote` is true, write Section "f" (Remote Setup) with tools and configuration details

## Verification
Confirm:
- Sections A and B are present from position-start-date-contact-info
- Conditional sections (C-D-E-F) are included exactly when their attributes are true
- No duplicate sections exist
- All fields contain correct values from the work order

## Constraints / Guardrails
- Must use reuse reference for foundational sections
- Conditional sections depend on at most two attributes
- No section may be included unless its attribute condition is met
- Exactly one copy of each section allowed
- Attribute values must come directly from the work order

## Output
Onboarding letter containing mandatory position/start date and contact information sections, plus conditionally included sections based on employee attributes
