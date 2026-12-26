---
name: multi-select-ol08-r04
description: |
  Provisional Skill: Section Inclusion Based on Attributes with Shared Parts
---

# Section Inclusion Based on Attributes with Shared Parts

## Purpose
Includes task-specific sections in onboarding letters based on employee attributes while reusing foundational sections from a shared skill.

## When to Use
When provisioning onboarding letters requiring conditional sections for training, relocation, and access slots, while always including foundational sections.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cohort_training (boolean)
- support_requested (boolean)
- company_equipment (boolean)
- normally_remote (boolean)

## Workflow
1. [reuse skill: always-required-sections | when: foundational sections needed | provides: mandatory sections a and b]
2. If `cohort_training` is true, write section `c` with training details
3. If `support_requested` is true, write section `e` with relocation support details
4. Always write section `f` with exact date `2027-09-27 14:00 UTC` for access slot
5. Write section `d` (benefit name) only if `company_equipment` is true or `normally_remote` is true (unresolved condition)

## Verification
Confirm:
- Sections `a` and `b` are delegated via reuse reference
- Sections `c` and `e` appear only when their conditions are met
- Section `f` contains exact date `2027-09-27 14:00 UTC`
- Section `d` is included only under unresolved conditions

## Constraints / Guardrails
- Reuse reference must be placed near foundational sections
- Field values must match reference data exactly
- Conditional sections cannot override required sections
- Unresolved conditions for section `d` require further validation

## Output
Onboarding letter with mandatory foundational sections and conditional task-specific sections based on employee attributes
