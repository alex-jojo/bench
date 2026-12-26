---
name: onboarding-section-rules
description: |
  Determines which sections to include in an onboarding letter based on employee attributes by reusing foundational sections
---

# Onboarding Section Inclusion Rules

## Purpose
Specifies which sections must be included in an onboarding letter based on employee attributes like remote work status and equipment needs, while reusing foundational sections for position/start date and contact info.

## When to Use
When generating an onboarding letter for an employee with known attributes.

## Inputs / Expected Context
- normally_remote: Boolean indicating if the employee works remotely
- company_equipment: Boolean indicating if the company provides equipment
- support_requested: Boolean indicating if relocation support was requested
- cohort_training: Boolean indicating if cohort training is required

## Workflow
1. [reuse skill: position-start-date-contact-info | when: any employee | provides: position/start date and contact info]
2. If company_equipment is true, write Section D (Handover Details)
3. If support_requested is true, write Section E (Relocation Support)
4. If normally_remote is true, write Section F (Access Slot)

## Verification
Confirm:
- Sections A and B are always present through reused skill
- Sections D, E, and F appear only when their conditions are met
- No duplicate sections exist in the final draft

## Constraints / Guardrails
- Must include exactly one copy of sections A and B through reuse
- Conditional sections (D, E, F) are only added when their flags are true
- No section may appear more than once in the final draft

## Output
A complete onboarding letter with required sections based on employee attributes
