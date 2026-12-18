---
name: multi-select-ol02-r08
description: |
  Relocation Support Exclusion and Unrelated Sections with atomic reuse
---

# Relocation Support Exclusion and Unrelated Sections

## Purpose
Filters required sections based on employee attributes while delegating mandatory appointments and remote access to atomic skills.

## When to Use
- When evaluating section requirements for onboarding work orders
- When `cross_city_move = false` and `support_requested = false`

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: mandatory a/f sections]
2. If `cross_city_move = false` and `support_requested = false`, exclude section e
3. If `normally_remote = false`, exclude section f
4. If `company_equipment = false`, exclude section d
5. If `cohort_training = false`, exclude section c
6. Avoid sections x and y unless explicitly tied to remote status

## Verification
Confirm a/f are handled by atomic skill
Ensure e is excluded when cross_city_move and support_requested are false
Verify other sections are excluded based on their conditions

## Constraints / Guardrails
- Relies on atomic skill for a/f requirements
- Maintains exclusion rules for e/d/c
- Does not handle conditional requirements for x/y
- Must be used with atomic skill for complete section logic

## Output
Filtered set of required sections based on employee attributes
