---
name: multi-select-ol09-r03
description: |
  Provisional Skill: Section Inclusion Based on Attributes with Shared Reuse
---

# Provisional Skill: Section Inclusion Based on Attributes  
## Purpose
Determines which sections to include in an onboarding letter based on employee attributes, reusing foundational sections through delegation.

## When to Use
- When generating an onboarding letter where sections a and b are always required, and other sections depend on specific employee attributes.

## Inputs / Expected Context
- Employee attributes: `cohort_training`, `company_equipment`, `cross_city_move`, `support_requested`, `normally_remote`.
- Reference data for all sections, including always-required sections a and b.
- [reuse skill: always-required-sections-a-b | when: foundational sections required | provides: Position & Start Date, Contact Name & Email]

## Workflow
1. [reuse skill: always-required-sections-a-b | when: foundational sections required | provides: Position & Start Date, Contact Name & Email]
2. If `company_equipment` is true, write section "d" (Handover Details) with correct values.
3. If `normally_remote` is true, write section "f" (Access Slot) with correct values.
4. Ensure all sections appear exactly once with correct field values.

## Verification
- Confirm sections a and b are delegated correctly from the shared skill.
- Validate sections d and f are included based on attribute conditions.
- Ensure no duplicates or missing sections in the draft.

## Constraints / Guardrails
- Sections must be included exactly once; duplicates invalidate the draft.
- Field values must match reference data for correctness.
- Attribute conditions must be explicitly checked before writing conditional sections.

## Output
- A completed onboarding letter containing all required sections with accurate, unambiguous details.
