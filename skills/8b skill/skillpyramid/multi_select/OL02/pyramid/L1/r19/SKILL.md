---
name: multi-select-ol02-r19
description: |
  Onboarding Section Selection Based on Employee Attributes with Atomic Reuse
---

# Onboarding Section Selection Based on Employee Attributes

## Purpose
Selects required onboarding sections using atomic capabilities for appointments and remote access.

## When to Use
- When selecting sections based on employee attributes
- When using atomic skills for mandatory sections

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: a and/or f]
2. If `support_requested = true`, add "e" (Relocation support)
3. If `company_equipment = true`, add "d" (Equipment handover)
4. If `cohort_training = true`, add "c" (Training schedule)
5. Exclude "y" (Anniversary benefit) as unsupported

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Ensure "e", "d", and "c" are added based on attribute values
Verify "y" is excluded

## Constraints / Guardrails
- Requires atomic skill for mandatory sections
- Only handles "a" and "f" through reuse
- Other sections follow explicit policy rules
- Does not manage conditional requirements for "e", "d", or "c"

## Output
Set containing "a"/"f" from atomic skill and "e"/"d"/"c" based on attribute values
