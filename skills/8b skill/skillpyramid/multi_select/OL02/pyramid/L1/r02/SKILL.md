---
name: multi-select-ol02-r02
description: |
  Onboarding Section Selection Based on Employee Attributes with Atomic Reuse
---

# Provisional Skill: Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections based on employee attributes using atomic capabilities for appointments and remote access.

## When to Use
- When selecting sections for new hires
- When attributes like `cross_city_move` or `normally_remote` are known

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: a and/or f]
2. Add "b" (Onboarding contact) regardless of attributes
3. Add "d" (Equipment handover) if `company_equipment` is true
4. Add "c" (Training schedule) if `cohort_training` is true
5. Exclude "f" (Remote access) when `normally_remote` is false (handled by reused skill)
6. Never add "x" (Referral award) or "y" (Anniversary benefit) for new hires

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Ensure "b", "d", and "c" are added based on their conditions
Verify "x" and "y" are excluded

## Constraints / Guardrails
- Relies on atomic skill for conditional sections
- Does not handle non-atomic sections like "b", "d", or "c"
- Must be used with clear attribute values

## Output
Set containing "a", "b", "c", "d", and/or "f" based on attribute values
