---
name: multi-select-ol03-r14
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes while reusing foundational sections for all employees.

## When to Use
When generating an onboarding letter for an employee with specific attributes (cohort_training, cross_city_move, support_requested, normally_remote, company_equipment).

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- Attributes: cohort_training, cross_city_move, support_requested, normally_remote, company_equipment

## Workflow
[reuse skill: position-start-date-contact-info | when: letter generation | provides: position/start date and contact info]

1. Write Section A (Position & Start Date) with the employee's position name and start date
2. Write Section B (Contact Info) with the employee's contact name and email address
3. If `support_requested` is true, include Section E (Relocation Support)
4. If `cross_city_move` is true or `support_requested` is true, include Section D (Handover Details)
5. If `cohort_training` is true, include Section C (Training)
6. If `company_equipment` is true and `normally_remote` is false, include Section F (Equipment Details)

## Verification
Confirm:
- Sections A and B are included via reuse of position-start-date-contact-info
- Conditional sections (C/D/E/F) are included based on attribute values
- No duplicate sections exist
- All required fields are present in the final draft

## Constraints / Guardrails
- Must use the position-start-date-contact-info skill for mandatory sections
- Conditional sections depend on specific attribute values
- No section can be included unless explicitly triggered by an attribute
- Equipment section (F) has ambiguous inclusion criteria

## Output
A complete onboarding letter with mandatory sections A/B and conditional sections based on employee attributes
