---
name: multi-select-ol01-r12
description: |
  Onboarding section selection based on employee facts
---

# Multi-Select Onboarding Sections

## Purpose
Delegate section selection to a fact-based requirements skill.

## When to Use
When determining which onboarding sections to add based on employee facts.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: cohort_training, company_equipment, normally_remote, cross_city_move, support_requested | provides: required sections based on facts]

## Verification
Confirm that all required sections are added and no untested possibilities are included.

## Constraints / Guardrails
- Only use the onboarding-requirements skill for section eligibility.
- Do not add sections without explicit fact support.
- Ensure no duplicate or missing sections in the draft.

## Output
Expected sections based on the employee's facts and company policy.
