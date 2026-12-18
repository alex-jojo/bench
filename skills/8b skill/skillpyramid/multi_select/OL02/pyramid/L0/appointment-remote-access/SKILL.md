---
name: appointment-remote-access
description: |
  Determines required sections "a" (Appointment) and "f" (Remote access) based on employee attributes
---

# Appointment and Remote Access

## Purpose
Determines required sections "a" (Appointment) and "f" (Remote access) based on employee attributes.

## When to Use
- When `cross_city_move = true` (requires "a")
- When `normally_remote = true` (requires "f")

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move = true | provides: Appointment]
2. [reuse skill: appointment-remote-access | when: normally_remote = true | provides: Remote access]
3. Exclude other sections based on policy rules

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Ensure no other sections are included

## Constraints / Guardrails
- Only applies to "a" and "f"
- Does not handle conditional requirements for other sections
- Must be used in conjunction with other section rules

## Output
Set containing "a" and/or "f" based on attribute values
