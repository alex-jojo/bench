---
name: multi-select-ol09-r12
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing foundational sections for Position & Start Date and Contact Info.

## When to Use
- When generating an onboarding letter with conditional section inclusion.
- Requires employee attributes like `normally_remote`, `company_equipment`, etc.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.
- Reference data for all sections, including always-required sections a and b.

## Workflow
1. [reuse skill: always-required-sections-a-b | when: foundational sections needed | provides: Position & Start Date, Contact Name & Email]
2. If `normally_remote` is **true**, include Section D (Handover Details) and Section F (Access Slot).
3. If `company_equipment` is **true** and `cross_city_move` is **true**, include Section C (Equipment & Move Details).
4. If `support_requested` is **true**, include Section E (Relocation Support).
5. Ensure all sections appear exactly once with correct field values.

## Verification
- Confirm sections a and b are included via reuse with accurate data.
- Validate conditional sections (D, F, C, E) are present only when their attributes are true.
- Ensure no duplicates or missing sections.

## Constraints / Guardrails
- Reuse reference for sections a and b is mandatory.
- Conditional sections depend on at most two attributes.
- Field values must match reference data for correctness.

## Output
- A completed onboarding letter with mandatory sections a and b, plus conditional sections based on employee attributes.
