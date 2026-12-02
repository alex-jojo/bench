---
name: multi-select-ol01-r14
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules  

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, reusing mandatory sections from a canonical skill.

## When to Use
- When generating an onboarding letter for any employee
- After delegating mandatory sections to the canonical skill

## Inputs / Expected Context
- Employee's position name
- Start date of employment
- Contact name
- Email address
- Cohort training flag (`cohort_training`)
- Relocation support request flag (`support_requested`)
- Cross-city move flag (`cross_city_move`)
- Company equipment flag (`company_equipment`)
- Normally remote flag (`normally_remote`)

## Workflow
1. [reuse skill: position-start-date-contact-details | when: always | provides: Position & Start Date and Contact Details]
2. If `cohort_training: true`, include Section "c" (Training Session & Date)
3. If `support_requested: true`, include Section "b" (Contact Details) [already covered by reuse]
4. If `cross_city_move: true`, include Section "d" (Relocation Details)
5. If `company_equipment: true` or `normally_remote: true`, include Section "e" (Equipment/Remote Work)

## Verification
- Confirm mandatory sections "a" and "b" are included via reuse
- Validate conditional sections match flag states
- Ensure no duplicate sections are added

## Constraints / Guardrails
- Always reuse mandatory sections from the canonical skill
- Conditional sections must depend on explicit flag states
- Do not modify the canonical skill's structure or content
- Fields must match reference data exactly

## Output
- A completed onboarding letter with mandatory sections "a" and "b" via reuse, and conditional sections based on employee attributes
