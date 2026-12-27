---
name: multi-select-ol01-r13
description: |
  Provisional Skill: Delegates section selection to onboarding-requirements based on employee facts
---

# Provisional Skill: Section Selection Logic

## Purpose
Delegates section selection to a specialized onboarding requirements skill based on employee facts.

## When to Use
When determining which sections to add for an onboarding work order based on employee attributes.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: employee facts | provides: section selection logic]

## Verification
Confirm that the delegated skill correctly applies the policy to the provided facts.

## Constraints / Guardrails
- Only delegates to onboarding-requirements when facts are explicitly provided
- Maintains strict policy alignment with the given facts
- Does not introduce untested possibilities

## Output
Expected section IDs based on the employee's facts and company policy
