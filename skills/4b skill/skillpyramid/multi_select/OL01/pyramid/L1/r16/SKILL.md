---
name: multi-select-ol01-r16
description: |
  Provisional Skill: Adds onboarding sections based on employee facts via reuse reference
---

# Provisional Skill: Adds onboarding sections based on employee facts via reuse reference

## Purpose
Delegates section selection to a canonical skill based on employee facts

## When to Use
When determining which onboarding sections to add based on employee attributes

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: cohort_training is true | provides: Training schedule (c)]
[reuse skill: onboarding-requirements | when: company_equipment is true | provides: Equipment handover (d)]
[reuse skill: onboarding-requirements | when: normally_remote is true | provides: Remote access (f)]
[reuse skill: onboarding-requirements | when: support_requested is true | provides: Relocation support (e)]
[reuse skill: onboarding-requirements | when: cross_city_move is true | provides: Appointment (a)]

## Verification
Check that all required sections are added exactly once based on the employee's facts

## Constraints / Guardrails
- Only reuse sections explicitly defined in onboarding-requirements
- Do not add sections without corresponding fact triggers
- Maintain policy of not assuming section requirements based on names

## Output
Expected sections based on employee facts: a, c, d, e, f
