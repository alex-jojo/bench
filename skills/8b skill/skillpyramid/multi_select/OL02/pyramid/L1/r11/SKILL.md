---
name: multi-select-ol02-r11
description: |
  Skill with reuse of appointment-remote-access for mandatory sections
---

# Multi-Select Onboarding Rule 11

## Purpose
Determines required sections using shared atomic skills for appointments and remote access, with additional referral award for cross-city moves.

## When to Use
- When `cross_city_move = true` (triggers "a" via shared skill)
- When `normally_remote = true` (triggers "f" via shared skill)
- When `cohort_training = true` (triggers "x" referral award)

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: "a" and/or "f"]
2. If `cohort_training = true` and `cross_city_move = true`, add "x" (Referral award)
3. Exclude "d" (Equipment handover) unless `company_equipment = true` (policy exception)
4. Exclude "e" (Relocation support) when `support_requested = false` (policy rule)

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Check "x" appears with both cohort_training and cross_city_move
Ensure no other sections are included

## Constraints / Guardrails
- Relies on appointment-remote-access for core mandatory sections
- "x" is an exception requiring both cohort training and cross-city move
- Does not handle equipment or relocation support policies
- Must be used with other section rules for complete onboarding

## Output
Set containing "a" and/or "f" from shared skill, plus "x" when applicable
