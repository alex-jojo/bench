---
name: multi-select-ol01-r16
description: |
  Onboarding section selection rules with appointment delegation
---

# Onboarding Section Selection Rules

## Purpose
Determines required onboarding sections based on employee attributes and policy conditions.

## When to Use
When selecting onboarding sections for new employees, considering their training status, remote work habits, equipment provisions, and relocation needs.

## Inputs / Expected Context
- `cohort_training` (boolean)
- `company_equipment` (boolean)
- `cross_city_move` (boolean)
- `support_requested` (boolean)
- `normally_remote` (boolean)

## Workflow
1. [reuse skill: appointment-scheduling | when: always | provides: appointment scheduling]
2. Always add "b" (Onboarding contact)
3. Add "e" (Relocation support) if `support_requested` is true
4. Add "f" (Remote access) if `normally_remote` is true
5. Add "d" (Equipment handover) if `company_equipment` is true
6. Exclude "c" (Training schedule) when `cohort_training` is false

## Verification
Confirm all required sections are present in the draft and match policy conditions.

## Constraints / Guardrails
- "a" (Appointment) is handled by the appointment-scheduling skill
- "x" (Referral award) and "y" (Anniversary benefit) are never required
- Policies take precedence over trajectory artifacts

## Output
Curated list of required onboarding sections based on employee attributes
