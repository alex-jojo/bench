---
name: multi-select-ol09-r10
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with reusable foundational sections
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating foundational sections to a reusable skill.

## When to Use
- When generating an onboarding letter for an employee with attributes affecting section requirements.

## Inputs / Expected Context
- Employee attributes: `cross_city_move`, `company_equipment`, `cohort_training`, `normally_remote`, `support_requested`.
- Reference data for all sections, including always-required sections a and b.

## Workflow
[reuse skill: always-required-sections-a-b | when: letter generation | provides: Position & Start Date, Contact Name & Email]
1. If `cross_city_move` is true:
   - Write section "d" (Handover Details) with relocation coordinator info.
   - Write section "e" (Relocation Support) with support details and requested status.
2. If `cohort_training` is true:
   - Write section "f" (Training) with session name, date, and location.
3. If `company_equipment` is true:
   - Write section "c" (Equipment Benefits) with benefit name and description.
4. If `normally_remote` is true:
   - Write section "g" (Remote Setup) with equipment guidelines and onboarding steps.

## Verification
- Confirm sections a and b are present via reuse reference.
- Validate conditional sections (d, e, f, c, g) appear only when their triggers are true.
- Ensure no duplicates and all fields match reference data.

## Constraints / Guardrails
- Reuse reference for sections a and b is mandatory.
- Conditional sections must follow exact attribute triggers.
- No section may appear more than once.

## Output
- A completed onboarding letter with mandatory sections a and b, plus conditional sections based on employee attributes.
