---
name: multi-select-ol03-r05
description: |
  Onboarding letter with mandatory foundational sections and conditional sections based on employee attributes
---

# Multi-Select Onboarding (R05)

## Purpose
Generates an onboarding letter with mandatory foundational sections provided by a reusable skill and conditional sections based on employee attributes.

## When to Use
When creating an onboarding letter for an employee with known attributes (cohort_training, support_requested, company_equipment, cross_city_move, normally_remote).

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- cohort_training (boolean)
- support_requested (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- normally_remote (boolean)

## Workflow
1. [reuse skill: position-start-date-contact-info | when: any employee attributes | provides: position/start date and contact info]
2. If `cohort_training` is true, write Section C (Training Session & Date)
3. If `support_requested` is true, write Section E (Relocation Contact & Deadline)
4. If `company_equipment` is true, write Section D (Company Equipment)
5. If `cross_city_move` is true, write Section F (Cross-City Move)
6. If `normally_remote` is true, write Section G (Remote Work)

## Verification
Confirm all required sections are present with correct field values. Mandatory sections A/B must be provided by the reused skill. Conditional sections should appear only when their corresponding flags are true.

## Constraints / Guardrails
- Must include exactly one copy of each required section
- Conditional sections are only included when their flags are true
- No section may appear more than once
- Must preserve all flag-dependent inclusion logic from original skill
- Reuse the position-start-date-contact-info skill for foundational sections

## Output
A complete onboarding letter containing mandatory position/start date and contact information sections from the reused skill, plus any applicable conditional sections based on employee attributes
