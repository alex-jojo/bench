---
name: multi-select-ol01-r02
description: |
  Provisional Skill: Adds onboarding sections based on employee facts through delegated verification
---

# Multi-Select Onboarding Requirements

## Purpose
Delegates section selection to a canonical skill that enforces fact-based onboarding configuration

## When to Use
When determining which onboarding sections to include based on employee attributes

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: cohort_training, company_equipment, normally_remote | provides: training schedule, equipment handover, remote access]
[reuse skill: onboarding-requirements | when: cross_city_move and not support_requested | provides: relocation support]
[reuse skill: onboarding-requirements | when: specific start date | provides: appointment]

## Verification
Confirm that all sections are added exactly when their corresponding fact is true, and that no untested sections are included

## Constraints / Guardrails
- Only use the canonical skill for section selection
- Do not add sections outside the defined facts
- Maintain strict policy alignment with fact-based inclusion

## Output
Onboarding section configuration matching the employee's attributes and company policy
