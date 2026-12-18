---
name: multi-select-ol09-r14
description: |
  Skill with reuse reference to appointment-onboarding for mandatory section a
---

# Multi-Select Onboarding Section Selector (R14)

## Purpose
Identifies required sections for onboarding work orders based on policy and facts.

## When to Use
When determining sections for onboarding workflows with the given facts.

## Inputs / Expected Context
- cohort_training (bool)
- company_equipment (bool)
- cross_city_move (bool)
- support_requested (bool)
- normally_remote (bool)

## Workflow
[reuse skill: appointment-onboarding | when: onboarding initiated | provides: mandatory appointment]
Add section "b" (Onboarding contact) as a required step.
Add section "c" (Training schedule) regardless of cohort_training status.
Add section "f" (Remote access) regardless of normally_remote status.
Add section "x" (Referral award) as an untested possibility.

## Verification
Confirm sections "a", "b", "c", "f", and "x" are included in the draft.

## Constraints / Guardrails
- Section "e" (Relocation support) is excluded when cross_city_move is false.
- Section "x" remains conditional due to lack of explicit policy linkage.

## Output
Sections "a", "b", "c", "f", and "x" added to the onboarding work order.
