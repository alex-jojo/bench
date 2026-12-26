---
name: section-inclusion-based-on-flags
description: |
  Includes onboarding sections based on employee attributes with reuse of foundational sections a and b.
---

# Section Inclusion Based on Flags

## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing foundational sections a and b.

## When to Use
- When generating an onboarding letter with conditional section requirements.
- After verifying foundational sections a and b are included via reuse.

## Inputs / Expected Context
- Employee attributes: `cross_city_move`, `support_requested`, `normally_remote`, `company_equipment`.
- Reference data for conditional sections e, d, c, f.

## Workflow
[reuse skill: always-required-sections-a-b | when: letter generation | provides: Position & Start Date, Contact Info]
1. If `cross_city_move` is true:
   - Write section "d" (Handover Details) with relocation instructions.
2. If `cross_city_move` is true and `support_requested` is true:
   - Write section "e" (Relocation Details) with support specifics.
3. If `company_equipment` is true:
   - Write section "f" (Company Equipment) with device details.

## Verification
- Confirm sections a and b are present via reuse with correct data.
- Validate conditional sections d, e, f appear exactly once when their triggers are true.
- Ensure no duplicates or missing sections in the draft.

## Constraints / Guardrails
- Sections a and b must be included via reuse; no direct writing allowed.
- Conditional sections may be omitted if their triggers are false.
- Field values must match reference data for correctness.

## Output
- A completed onboarding letter containing:
  - Sections a and b (via reuse) with accurate details
  - Conditional sections d, e, f when their triggers are true
