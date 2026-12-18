---
name: multi-select-ol09-r18
description: |
  Requires "Referral award" (x) when relocation support is requested, and includes "Appointment" (a) via onboarding protocol
---

# Relocation Support with Appointment

## Purpose
Adds "Referral award" (x) for relocation requests while leveraging standardized onboarding appointment process.

## When to Use
When `support_requested = true` and `cross_city_move = false`.

## Inputs / Expected Context
- `support_requested = true`
- `cross_city_move = false`

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
If `support_requested = true`, add section "x" (Referral award).  
Section "a" (Appointment) is guaranteed by the reused skill.  
Section "y" (Anniversary benefit) may be added based on untested start date criteria.

## Verification
Confirm "a" is included via reuse and "x" is added when conditions are met.

## Constraints / Guardrails
- "y" inclusion remains ambiguous without explicit start date policy
- "e" (Relocation support) excluded due to `cross_city_move = false`

## Output
Sections "a" (via reuse) and "x" (when applicable) added to the work order
