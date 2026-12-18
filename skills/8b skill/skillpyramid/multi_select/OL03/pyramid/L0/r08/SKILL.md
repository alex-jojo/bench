---
name: multi-select-ol03-r08
description: |
  Determines required sections for onboarding based on employee conditions
---

# Onboarding Section Selector

## Purpose
Identifies necessary onboarding sections based on employee attributes and company policies

## When to Use
When configuring onboarding sections for new hires with specific conditions

## Inputs / Expected Context
- cross_city_move (boolean)
- cohort_training (boolean)
- company_equipment (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: appointment-requirement | when: cross_city_move = true and cohort_training = true and company_equipment = true | provides: mandatory appointment section]

If cross_city_move = true:
   add "Onboarding contact (b)"
   if support_requested = true:
      add "Relocation support (e)"
   if normally_remote = true:
      add "Remote access (f)"

If company_equipment = true:
   add "Equipment handover (d)"

## Verification
Confirm presence of required sections based on conditions and check for proper reuse of appointment-requirement

## Constraints / Guardrails
- Must follow exact policy conditions for section inclusion
- Cannot add sections without explicit policy justification
- Reuse reference to appointment-requirement is mandatory

## Output
Curated list of onboarding sections matching employee conditions and company policies
