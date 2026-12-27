---
name: multi-select-ol01-r14
description: |
  Procedural skill for adding onboarding sections based on employee facts
---

# Multi-Select Onboarding Sections

## Purpose
Automatically add onboarding sections based on employee attributes and policy rules.

## When to Use
When processing a new employee's onboarding request with defined facts.

## Inputs / Expected Context
- cohort_training (boolean)
- company_equipment (boolean)
- cross_city_move (boolean)
- support_requested (boolean)
- normally_remote (boolean)

## Workflow
[reuse skill: onboarding-requirements | when: cohort_training or company_equipment or normally_remote | provides: section additions for a, c, d, f]

## Verification
Check that sections a (Appointment), c (Training schedule), d (Equipment handover), and f (Remote access) are added when their corresponding facts are true.

## Constraints / Guardrails
- Only adds sections explicitly required by the facts
- Does not include sections for untested possibilities like x or y
- Follows policy rules for fact-based section inclusion

## Output
Expected sections: a, c, d, f (based on fact truth values)
