---
name: multi-select-ol12-r19
description: |
  Onboarding Section Selection Based on Employee Attributes with mandatory appointment
---

# Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections based on employee attributes while enforcing mandatory appointment inclusion.

## When to Use
- When processing new employee onboarding workflows
- When policy requires mandatory appointment section (a)

## Inputs / Expected Context
- Employee attributes: cohort_training, company_equipment, normally_remote, support_requested, cross_city_move

## Workflow
[reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]
- Automatically adds section 'a' (Appointment) to the draft
- Evaluates conditional requirements for sections 'c', 'd', 'f', and 'e'

## Verification
- Confirm section 'a' is present in the draft
- Validate conditional sections match attribute values
- Ensure no unneeded sections (x, y) are included

## Constraints / Guardrails
- Must include section 'a' regardless of other conditions
- Section 'e' requires explicit support_requested = true
- Sections 'x' and 'y' are never required

## Output
- Section 'a' (Appointment) added
- Conditional sections 'c', 'd', 'f' added based on attributes
- Section 'e' added only if support_requested is true
