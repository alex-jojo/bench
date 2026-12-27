---
name: multi-select-ol01-r08
description: |
  Onboarding section selection based on employee facts and policy
---

# Multi-Select Onboarding Sections

## Purpose
Select required onboarding sections based on employee facts and policy rules.

## When to Use
When determining which onboarding sections to add for an employee based on their start date, training status, equipment needs, and remote work status.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)
- start_date (date)

## Workflow
[reuse skill: onboarding-requirements | when: start_date | provides: section selection based on facts]
[reuse skill: onboarding-requirements | when: cohort_training | provides: training schedule]
[reuse skill: onboarding-requirements | when: company_equipment | provides: equipment handover]
[reuse skill: onboarding-requirements | when: normally_remote | provides: remote access]

## Verification
- Check that sections match the employee's facts and policy.
- Ensure no untested sections are included.
- Confirm that relocation support (e) is excluded when cross_city_move is false.

## Constraints / Guardrails
- Only add sections explicitly required by the facts.
- Do not include sections based on unsupported assumptions.
- Maintain policy alignment for all decisions.

## Output
Required onboarding sections (a, c, d, f) based on employee facts and policy.
