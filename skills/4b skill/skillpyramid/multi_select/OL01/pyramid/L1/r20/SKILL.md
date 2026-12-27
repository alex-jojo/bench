---
name: multi-select-ol01-r20
description: |
  Skill that delegates section selection to onboarding-requirements based on employee facts
---

# Multi-Select Onboarding Requirements

## Purpose
Delegates section selection to onboarding-requirements skill based on employee facts

## When to Use
When determining required sections for onboarding based on employee attributes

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
[reuse skill: onboarding-requirements | when: support_requested is true and cross_city_move is false | provides: Relocation support (e)]
