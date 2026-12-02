---
name: multi-select-ol01-r13
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Mandatory Sections Delegated
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules  

## Purpose
Determines which conditional sections (c, d) to include in onboarding letters based on employee attributes, while delegating mandatory sections (a, b) to a reusable skill.

## When to Use
- When generating an onboarding letter for an employee with known attributes
- After ensuring mandatory sections (a, b) are included via reuse

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address
- `cohort_training` flag
- `cross_city_move` flag

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always | provides: position/start date and contact details]
2. If `cohort_training` is true, include Section "c" (Training Session & Date)
3. If `cross_city_move` is true, include Section "d" (Handover Method & Date)

## Verification
- Confirm mandatory sections (a, b) are included via reuse
- Validate Section "c" contains correct training session details when `cohort_training` is true
- Validate Section "d" contains accurate handover information when `cross_city_move` is true

## Constraints / Guardrails
- Always reuse position-start-date-contact-details for sections a and b
- Only include conditional sections c and d when their respective flags are true
- Maintain exact field values from reference data for all sections

## Output
- A completed onboarding letter containing:
  - Mandatory sections a and b via reuse
  - Conditional sections c and/or d based on employee attributes
