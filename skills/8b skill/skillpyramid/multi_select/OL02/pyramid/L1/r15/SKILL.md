---
name: multi-select-ol02-r15
description: |
  Skill for selecting onboarding sections with reuse of appointment-remote-access for mandatory sections
---

# Multi-Select Onboarding Sections

## Purpose
Selects required onboarding sections based on employee attributes, delegating mandatory "a" (Appointment) and "f" (Remote access) to the appointment-remote-access skill.

## When to Use
- When determining required sections for a new employee
- When attributes like `cross_city_move` or `normally_remote` apply

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: mandatory "a" and/or "f"]
2. If `cohort_training = true`, add "c" (Training schedule)
3. If `support_requested = true` and `cross_city_move = true`, add "e" (Relocation support)
4. Exclude other sections based on policy rules

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Ensure "c" is added when cohort_training is true
Verify "e" is added only when support_requested and cross_city_move are true

## Constraints / Guardrails
- Only handles "a", "c", "e", and delegates "f" to appointment-remote-access
- Does not handle conditional requirements for other sections
- Must be used with the appointment-remote-access skill for full functionality

## Output
Set containing "a"/"f" (based on attributes), "c" (if applicable), and "e" (if applicable)
