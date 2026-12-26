---
name: multi-select-ol03-r11
description: |
  Onboarding letter section inclusion rules with reuse of foundational sections
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating foundational sections to a reusable skill.

## When to Use
When generating an onboarding letter for an employee with known attributes (normally_remote, cross_city_move, support_requested, cohort_training, company_equipment).

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- normally_remote (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- cohort_training (boolean)
- company_equipment (boolean)

## Workflow
1. [reuse skill: position-start-date-contact-info | when: foundational sections needed | provides: position/start date and contact info]
2. If normally_remote is true, write Section F (Access Slot) with remote access details
3. If cross_city_move is true and support_requested is true, write relocation support sections
4. If cohort_training is true, write Section C (Cohort Training) with training details
5. If company_equipment is true, write Section D (Equipment) with equipment details

## Verification
Confirm:
1. Sections A and B are included via reuse with correct field values
2. Conditional sections (F, C, D, E) are included based on attribute values
3. No duplicate sections are present

## Constraints / Guardrails
- Must reuse position-start-date-contact-info for foundational sections
- Conditional sections only included when their respective attributes are true
- No sections included when their conditions are not met
- Must include exactly one copy of each section

## Output
A complete onboarding letter containing:
- Mandatory position/start date and contact information sections
- Conditional sections based on employee attributes
