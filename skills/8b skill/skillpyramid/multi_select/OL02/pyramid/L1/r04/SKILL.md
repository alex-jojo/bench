---
name: multi-select-ol02-r04
description: |
  Onboarding section selector with reuse of appointment and remote access rules
---

# Multi-Select Onboarding Section Selector

## Purpose
Selects required onboarding sections based on employee attributes, reusing atomic rules for appointments and remote access.

## When to Use
- When determining required sections for an onboarding work order
- When employee attributes influence section requirements

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
1. [reuse skill: appointment-remote-access | when: cross_city_move or normally_remote | provides: mandatory sections a and f]
2. Add "b" (Onboarding contact) as standard requirement
3. Add "e" (Relocation support) as default inclusion
4. Add "x" (Referral award) as optional benefit

## Verification
Confirm "a" and/or "f" are present based on attribute values
Verify "b", "e", and "x" are included as per policy

## Constraints / Guardrails
- Only applies to section selection logic
- Does not modify policy for optional sections
- Must be used with other section-specific rules

## Output
Set containing "a"/"f" (based on conditions), "b", "e", and "x"
