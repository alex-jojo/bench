---
name: multi-select-ol02-r06
description: |
  Skill with delegated appointment and remote access requirements
---

# Multi-Select Onboarding Rule 06

## Purpose
Determines required sections based on employee attributes, delegating appointment and remote access logic to a specialized skill.

## When to Use
- When evaluating section requirements for onboarding work orders
- When `support_requested` or `company_equipment` status needs consideration

## Inputs / Expected Context
- `cross_city_move` (boolean)
- `normally_remote` (boolean)
- `support_requested` (boolean)
- `company_equipment` (boolean)
- `cohort_training` (boolean)

## Workflow
[reuse skill: appointment-remote-access | when: cross_city_move = true or normally_remote = true | provides: a and f]

1. If `support_requested = true`, add "e" (Relocation support)
2. If `company_equipment = false`, exclude "d" (Equipment handover)
3. Include "y" (Anniversary benefit) and "x" (Referral award) as per policy

## Verification
Confirm "a" and/or "f" are present when cross_city_move or normally_remote is true
Check "e" is added when support_requested is true
Ensure "d" is excluded when company_equipment is false
Verify "y" and "x" are included as per policy

## Constraints / Guardrails
- Depends on appointment-remote-access for a/f logic
- "d" exclusion is policy-dependent
- "y" and "x" inclusion lacks explicit triggers
- Must be used with other section rules

## Output
Set containing "a"/"f" (based on movement/remote status), "e" (if requested), and "y"/"x" (as per policy)
