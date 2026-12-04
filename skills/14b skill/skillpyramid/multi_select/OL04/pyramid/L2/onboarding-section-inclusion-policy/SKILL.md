---
name: onboarding-section-inclusion-policy
description: |
  Abstract rule for onboarding letter section inclusion based on flag logic and reference data accuracy
---

# Onboarding Letter Section Inclusion Policy

## Purpose
Define universal rules for including sections in onboarding letters based on flag-driven conditional logic and exact reference data matching.

## When to Use
When generating onboarding letters for new employees, to determine which sections to include based on work order flags and reference data fields.

## Inputs / Expected Context
- Work order with flags: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`
- Reference data containing fields for all potential sections (e.g., `relocation_contact`, `training_session`, `access_slot`, etc.)

## Workflow
[reuse skill: onboarding-letter-section-policy | when: generating onboarding letters based on work order flags and reference data | provides: universal rules for section inclusion based on flag logic and reference data accuracy]

## Verification
- Confirm all required sections (a, b, and conditionally included sections) are present in the draft.
- Validate that all field values match the reference data exactly.
- Ensure no duplicate sections are included.

## Constraints / Guardrails
- Sections may depend on **at most two attributes** (e.g., `support_requested` and `cross_city_move` for section e).
- **Duplicate sections** invalidate the letter.
- **Field mismatches** (e.g., incorrect dates) prevent task success even if all required sections are present.
- **Unconditional sections a and b must always be included** regardless of flag states.

## Output
A complete onboarding letter draft containing exactly one copy of every required section with fields matching the reference data, structured according to flag-driven inclusion rules.
