---
name: multi-select-ol03-r13
description: |
  Onboarding letter with conditional sections based on employee attributes, delegating foundational sections to a shared skill
---

# Multi-Select Onboarding Letter (R13)

## Purpose
Generates an onboarding letter with conditional sections based on employee attributes, delegating foundational sections to a shared skill.

## When to Use
When creating an onboarding letter for an employee with known attributes (cohort_training, cross_city_move, normally_remote, company_equipment, support_requested).

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- cohort_training (boolean)
- cross_city_move (boolean)
- normally_remote (boolean)
- company_equipment (boolean)
- support_requested (boolean)

## Workflow
[reuse skill: position-start-date-contact-info | when: generating foundational info | provides: position/start date and contact details]

1. If `cohort_training` is true, include Section C (training details)
2. If `cross_city_move` is true and `support_requested` is true, include Section D (relocation support)
3. If `normally_remote` is true, include Section E (remote setup)
4. If `company_equipment` is true, include Section F (equipment details)

## Verification
Confirm:
- Sections A/B are included via reuse reference
- Conditional sections (C/D/E/F) appear only when their respective flags are true
- No duplicate sections exist in the final draft

## Constraints / Guardrails
- Must use exact section IDs from the catalog
- Conditional sections depend on up to two attributes
- No section may appear without its required fields
- Reuse reference must be included for all always-required sections

## Output
A complete onboarding letter with mandatory foundational sections and conditional sections based on employee attributes
