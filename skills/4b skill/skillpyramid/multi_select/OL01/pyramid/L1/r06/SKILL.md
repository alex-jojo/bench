---
name: multi-select-ol01-r06
description: |
  Skill Output: Uses onboarding-requirements to determine required sections based on employee facts
---

# Multi-Select Onboarding Sections

## Purpose
Delegates section selection to onboarding-requirements based on employee facts

## When to Use
When determining required onboarding sections from employee facts

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: employee facts are evaluated | provides: required sections]
The skill delegates section selection to onboarding-requirements, which applies the policy-based logic to determine which sections (a, c, d, f, etc.) should be added based on the provided facts.

## Verification
Check that the output sections match the policy-based requirements from onboarding-requirements

## Constraints / Guardrails
- Only uses sections determined by onboarding-requirements
- Does not add untested or unsupported sections
- Follows the fixed company policy for section application

## Output
Sections added based on the employee's facts and company policy
