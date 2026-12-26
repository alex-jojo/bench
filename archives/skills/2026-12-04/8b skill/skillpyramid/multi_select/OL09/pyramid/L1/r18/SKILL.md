---
name: multi-select-ol09-r18
description: |
  Section Inclusion Rules Based on Employee Attributes (reused sections a and b)
---

# Section Inclusion Rules Based on Employee Attributes

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, delegating foundational sections to a shared skill.

## When to Use
- When generating an onboarding letter with conditional section requirements.
- When sections a and b are always required (delegated to a shared skill).

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.
- Reference data for all sections, including sections a and b.

## Workflow
1. [reuse skill: always-required-sections-a-b | when: sections a and b required | provides: Position & Start Date, Contact Name & Email]
2. If `cohort_training` is true, write section "c" (Training Session & Date).
3. If `normally_remote` is true, write section "f" (Access Slot).
4. If `support_requested` is true and `cross_city_move` is true, write section "x" (Referral Code).
5. Ensure all sections appear exactly once with correct field values.

## Verification
- Confirm sections a and b are delegated via reuse reference.
- Validate conditional sections (c, f, x) are included based on attribute values.
- Ensure no duplicates or missing sections.

## Constraints / Guardrails
- Sections must be included exactly once; duplicates invalidate the draft.
- Field values must match reference data for correctness.
- Section "x" remains untested and conditionally included.

## Output
- A completed onboarding letter with mandatory sections a and b (via reuse), and conditional sections c, f, or x as applicable.
