---
name: multi-select-ol09-r16
description: |
  Generates an onboarding letter with attribute-dependent sections while reusing foundational sections a and b from a dedicated skill.
---

# Provisional Skill with Reused Foundational Sections

## Purpose
Generates an onboarding letter with attribute-dependent sections while reusing foundational sections a and b from a dedicated skill.

## When to Use
- When creating an onboarding letter requiring sections c, d, e, f, and optionally others, while always including sections a and b.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.
- Reference data for section-specific fields (e.g., `access_slot`, `relocation_support_details`).
- Employee's position, start date, contact name, and email (provided by the reused skill).

## Workflow
[reuse skill: always-required-sections-a-b | when: letter foundation | provides: Position & Start Date, Contact Name & Email]
1. Write section "c" (Cohort Training) with `cohort_training: true` if applicable.
2. Write section "d" (Equipment Provision) with `company_equipment: true` if applicable.
3. Write section "e" (Relocation Status) with `cross_city_move: true` and `support_requested` status.
4. Write section "f" (Access Slot) with correct `access_slot` date from reference data.
5. Validate all sections are included exactly once with accurate field values.

## Verification
- Confirm sections a and b are provided via reuse with correct data.
- Ensure sections c, d, e, f are present once with accurate field values.
- Check for no duplicates or missing sections.

## Constraints / Guardrails
- Sections a and b must be reused exactly once; local implementation invalidates the draft.
- Section f requires precise `access_slot` alignment with reference data.
- Field value accuracy for all sections is mandatory for task success.

## Output
- A completed onboarding letter containing all required sections with accurate, unambiguous details.
