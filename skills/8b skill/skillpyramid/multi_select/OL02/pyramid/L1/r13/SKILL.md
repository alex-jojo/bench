---
name: multi-select-ol02-r13
description: |
  Skill with reuse reference to atomic appointment-remote-access skill
---

# Multi-Select Onboarding - R13

## Purpose
Determines required sections for cross-city moves with relocation support, incorporating atomic appointment and remote access rules.

## When to Use
- When `cross_city_move = true` and `support_requested = true`

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move = true | provides: a]
2. [reuse skill: appointment-remote-access | when: normally_remote = true | provides: f]
3. If `support_requested = true`, add "c" (Training schedule)
4. Add "x" (Referral award) and "y" (Anniversary benefit) as optional benefits
5. Exclude "e" (Relocation support) based on policy exclusion

## Verification
Confirm "a" is present when cross_city_move is true
Confirm "f" is present when normally_remote is true
Ensure "c", "x", and "y" are added under support_requested = true
Verify "e" is excluded as per policy

## Constraints / Guardrails
- Relies on atomic appointment-remote-access skill for mandatory sections
- "x" and "y" remain optional without explicit policy justification
- Excludes "e" as per observed trajectory
- Must be used with other section rules for complete onboarding

## Output
Set containing "a", "f", "c", "x", and "y" under specified conditions
