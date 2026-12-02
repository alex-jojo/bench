---
name: multi-select-ol09-r09
description: |
  Determines onboarding letter sections based on employee attributes, reusing foundational sections a and b from a shared skill.
---

# Onboarding Letter Section Inclusion Rules  
## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing foundational sections a and b from a shared skill.

## When to Use
- When generating an onboarding letter for an employee with attributes that determine section requirements.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.
- Reference data for sections c (Training Details), d (Relocation Details), e (Equipment), f (Benefits), g (Handover).

## Workflow
1. [reuse skill: always-required-sections-a-b | when: always | provides: Position & Start Date, Contact Name & Email]
2. Write section "c" (Training Details) if `cohort_training` is true.
3. Write section "d" (Relocation Details) only if `support_requested` is true, despite `cross_city_move` being true.
4. Write section "e" (Equipment) only if `company_equipment` is true.
5. Write section "f" (Benefits) conditionally based on `normally_remote` and `cross_city_move` (untested logic).
6. Write section "g" (Handover) if `handover_method` and `handover_date` are present in reference (untested inclusion).

## Verification
- Confirm sections a and b are delegated via reuse reference with correct fields.
- Validate conditional sections (c, d, e, f, g) appear only when their attributes trigger inclusion.
- Ensure no duplicates or missing required sections.

## Constraints / Guardrails
- Reuse reference for sections a and b must be unconditional.
- Conditional sections may have unresolved logic; further testing required.
- Field values must match reference data for correctness.

## Output
- A completed onboarding letter with mandatory sections a and b, and conditional sections based on employee attributes.
