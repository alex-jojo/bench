---
name: multi-select-ol03-r18
description: |
  Onboarding Letter Section Inclusion Rules with Reuse
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating foundational sections to a reusable skill.

## When to Use
When generating an onboarding letter for an employee with specific attributes like training needs, relocation status, or remote work patterns.

## Inputs / Expected Context
- Employee's position name
- Start date
- Contact name
- Email address
- cohort_training (boolean)
- support_requested (boolean)
- cross_city_move (boolean)
- normally_remote (boolean)

## Workflow
1. [reuse skill: position-start-date-contact-info | when: position/start_date and contact info are provided | provides: mandatory sections A and B]
2. If `cohort_training` is true, write Section C (Training Details)
3. If `support_requested` is true, write Section D (Relocation Handover) and Section E (Support Details)
4. If `cross_city_move` is true and `support_requested` is false, write Section D (Relocation Handover) without Section E

## Verification
Confirm:
- Sections A and B are included via reuse
- Sections C, D, and E appear based on flag values
- No duplicate sections exist
- All fields contain correct values

## Constraints / Guardrails
- Must delegate sections A and B to position-start-date-contact-info
- Conditional sections (C/D/E) follow exact flag dependencies
- No changes to flag-based logic
- Maintains original error handling for invalid inputs

## Output
A complete onboarding letter with mandatory sections A/B and conditional sections C/D/E based on employee attributes
