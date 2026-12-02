---
name: multi-select-ol08-r19
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules with Shared Foundation
---

# Provisional Skill: Onboarding Letter Section Inclusion Rules

## Purpose
Determines which sections to include in onboarding letters based on employee attributes, using a shared foundation for mandatory sections.

## When to Use
When generating onboarding letters with conditional section inclusion, leveraging the shared foundation for required sections.

## Inputs / Expected Context
- employee's position
- start date
- contact name
- email address
- cross_city_move (boolean)
- support_requested (boolean)
- cohort_training (boolean)
- company_equipment (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: always-required-sections | when: letter foundation needed | provides: sections a and b]

1. If cross_city_move: true and support_requested: true, write section "e"
2. If cohort_training: true, write section "c"
3. If company_equipment: true, write section "d"
4. If normally_remote: true, write section "f"

## Verification
Confirm:
- Sections a and b are included via reuse
- Conditional sections (c, d, e, f) are present when attributes trigger them
- No duplicates exist for required sections

## Constraints / Guardrails
- Must use the shared foundation for sections a and b
- Conditional sections follow exact attribute combinations
- No section may appear more than once

## Output
Onboarding letter with mandatory sections a and b, plus conditionally included sections based on employee attributes
