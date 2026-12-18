---
name: multi-select-ol02-r14
description: |
  Skill with reuse of atomic appointment-remote-access for mandatory sections
---

# Skill with Reuse of Atomic Appointment-Remote-Access for Mandatory Sections

## Purpose
Selects mandatory sections "a" (Appointment) and "f" (Remote access) using the atomic skill, while handling optional sections x and y through separate logic.

## When to Use
- When determining mandatory sections for onboarding work orders
- When `cross_city_move` or `normally_remote` attributes are present

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: a and f]
   - This atomic skill handles mandatory "a" (Appointment) for cross_city_move and "f" (Remote access) for normally_remote
2. Add "x" (Referral award) as an optional benefit for new hires
3. Add "y" (Anniversary benefit) for employees reaching milestone anniversaries
4. Exclude "e" (Relocation support) when `support_requested` is false

## Verification
- Confirm "a" is present when cross_city_move is true
- Confirm "f" is present when normally_remote is true
- Ensure "x" and "y" are added without direct attribute dependency
- Verify "e" is excluded when support_requested is false

## Constraints / Guardrails
- Relies on atomic skill for a and f logic
- Handles x and y as optional, policy-driven sections
- Does not manage conditional requirements for other sections
- Must be used with policies for x, y, and e

## Output
Set containing "a" and/or "f" from atomic skill, plus optional "x" and "y" based on policy
