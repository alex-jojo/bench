---
name: multi-select-ol01-r05
description: |
  Delegates section selection to onboarding-requirements based on employee facts
---

# Multi-Select Onboarding Sections

## Purpose
Delegates section selection to a lower-level skill that applies sections based on employee facts.

## When to Use
When determining which onboarding sections to add based on employee attributes like cohort training, equipment issuance, remote work status, etc.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: employee facts are known | provides: required sections based on policy]

## Verification
Confirm that the added sections match exactly the ones returned by onboarding-requirements, with no extras or omissions.

## Constraints / Guardrails
- Only applies sections explicitly required by the policy
- Does not add sections for untested possibilities
- Ensures exact match between facts and sections

## Output
List of onboarding sections (a, d, e) based on the employee's facts and company policy
