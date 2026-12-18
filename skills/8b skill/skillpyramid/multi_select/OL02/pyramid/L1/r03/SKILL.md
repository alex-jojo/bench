---
name: multi-select-ol02-r03
description: |
  Onboarding sections for remote employees with relocation support, delegating mandatory sections to atomic capabilities
---

# Onboarding Sections for Remote Employees with Relocation Support

## Purpose
Determines required onboarding sections for remote employees with relocation support by delegating mandatory sections to atomic capabilities.

## When to Use
- When an employee starts on a specific date
- When the employee usually works remotely (`normally_remote = true`)
- When relocation support is requested (`support_requested = true`)

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)
- `start_date` (date)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: mandatory sections "a" and "f"]
2. If `start_date` is provided, add "y" (Anniversary Benefit)
3. If `support_requested = true` and `company_equipment = false`, add "e" (Relocation support)
4. If `cohort_training = true`, add "c" (Training schedule)

## Verification
Confirm "a" and "f" are present when cross_city_move or normally_remote is true via the shared skill
Verify "y" is added with valid start_date
Check "e" is included when support_requested and company_equipment are both true
Ensure "c" is added when cohort_training is true

## Constraints / Guardrails
- Only applies to the specified conditions
- Does not handle conditional requirements for other sections
- Must be used in conjunction with other section rules

## Output
Set containing "a", "f", "y", "e", and/or "c" based on attribute values
