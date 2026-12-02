---
name: multi-select-ol09-r06
description: |
  Section Inclusion Rules Based on Employee Attributes (reusing foundational sections)
---

# Section Inclusion Rules Based on Employee Attributes

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing foundational sections a and b.

## When to Use
- When generating an onboarding letter with conditional section inclusion.
- Requires employee attributes like `cohort_training`, `cross_city_move`, and `normally_remote`.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `cross_city_move`, `normally_remote`, `support_requested`.
- Reference data for all sections, including sections a and b.

## Workflow
1. [reuse skill: always-required-sections-a-b | when: foundational sections required | provides: Position & Start Date, Contact Name & Email]
2. If `cohort_training` is true, write section "c" (Training Session & Date).
3. If `cross_city_move` is true, write section "e" (Relocation Contact & Deadline).
4. If `normally_remote` is true, write section "f" (Access Slot).
5. If `support_requested` is true, write section "x" (Referral Code) only if no other conditional sections are present.

## Verification
- Confirm sections a and b are included via reuse with correct data.
- Validate conditional sections (c, e, f, x) are added only when their attributes are true.
- Ensure no duplicates and all sections meet field value requirements.

## Constraints / Guardrails
- Sections a and b must be included exactly once via reuse.
- Conditional sections may not override each other; prioritize based on attribute truthiness.
- Section "x" is only allowed when no other conditional sections are present.

## Output
- A completed onboarding letter with mandatory sections a and b, plus conditional sections based on employee attributes.
