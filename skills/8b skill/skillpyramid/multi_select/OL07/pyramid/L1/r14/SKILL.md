---
name: multi-select-ol07-r14
description: |
  Onboarding section selection rules with mandatory appointment delegation
---

# Onboarding Section Selection Rules

## Purpose
Determines required onboarding sections based on employee attributes and workflow needs.

## When to Use
When selecting sections for new employee onboarding workflows.

## Inputs / Expected Context
- Employee attributes: cohort_training, cross_city_move, support_requested, company_equipment, normally_remote
- Onboarding workflow parameters

## Workflow
[reuse skill: appointment-required | when: onboarding workflow initiated | provides: mandatory appointment]
1. Always include section "b" (Onboarding contact) as mandatory
2. Include section "f" (Remote access) if cohort_training = true
3. Include section "d" (Equipment handover) if cross_city_move = true
4. Include section "y" (Anniversary benefit) for cross_city_move = true
5. Exclude section "e" (Relocation support) when support_requested = false

## Verification
Confirm sections a (via appointment-required), b, d, y, and f (based on conditions) are present in the draft.

## Constraints / Guardrails
- Section "a" is always required through delegated skill
- Section "e" is excluded unless support_requested = true
- Section "y" inclusion is based on observed patterns, not explicit policy

## Output
Curated list of required onboarding sections with mandatory appointment
