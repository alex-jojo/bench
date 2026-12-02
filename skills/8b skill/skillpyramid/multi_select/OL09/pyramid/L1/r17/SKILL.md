---
name: multi-select-ol09-r17
description: |
  Defines conditional section inclusion rules for onboarding letters, reusing foundational sections a and b from a dedicated skill.
---

# Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, reusing foundational sections a and b from a dedicated skill.

## When to Use
- When generating an onboarding letter with conditional section requirements.
- After ensuring sections a and b are included via the always-required-sections-a-b skill.

## Inputs / Expected Context
- Employee attributes: `cross_city_move`, `support_requested`, `company_equipment`, `cohort_training`, `normally_remote`.
- Reference data for sections d, e, and any additional sections.

## Workflow
[reuse skill: always-required-sections-a-b | when: foundational sections required | provides: Position & Start Date, Contact Name & Email]

1. If `cross_city_move` is true, include section "d" (Handover Details) with correct fields.
2. If `cross_city_move` is true **and** `support_requested` is true, include section "e" (Relocation Details) with correct fields.
3. If `company_equipment` is true, include section "f" (Equipment Details) with correct fields.
4. If `cohort_training` is true, include section "c" (Training Details) with correct fields.
5. Ensure no duplicates and verify all included sections match reference data.

## Verification
- Confirm sections a and b are present via the reuse reference.
- Validate conditional sections d, e, and f are included/excluded based on attribute values.
- Ensure no duplicate sections and all fields match reference data.

## Constraints / Guardrails
- Cannot include sections a and b directly; must use the reuse reference.
- Conditional sections must follow exact attribute dependencies.
- Duplicates or missing sections invalidate the draft.

## Output
- A completed onboarding letter with sections a and b reused from always-required-sections-a-b, and conditional sections d, e, or f as required.
