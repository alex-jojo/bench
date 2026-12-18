---
name: multi-select-ol02-r20
description: |
  Onboarding section selector with atomic capability reuse for mandatory sections
---

# Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections using atomic capabilities for mandatory sections and policy rules for conditional sections.

## When to Use
- When selecting onboarding sections based on employee attributes
- When `cross_city_move` or `normally_remote` attributes are present

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: mandatory sections a and f]
2. Always add "b" (Onboarding Contact)
3. If `cohort_training` is true, add "c" (Training Schedule)
4. If `cross_city_move` is true and `support_requested` is true, add "e" (Relocation Support)
5. If `company_equipment` is true and `cross_city_move` is false, add "d" (Equipment Handover)
6. Exclude "x" (Referral Award) and "y" (Anniversary Benefit) as they lack policy basis

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Verify "b" is always included
Check conditional sections based on attribute values

## Constraints / Guardrails
- Delegates mandatory sections to atomic skill
- Maintains policy exclusions for d, e, x, y
- Requires atomic skill for base mandatory sections
- Does not handle conditional requirements for other sections

## Output
Set containing "a", "b", and conditionally "c", "d", "e" based on attribute values
