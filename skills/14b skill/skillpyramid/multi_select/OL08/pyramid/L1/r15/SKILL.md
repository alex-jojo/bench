---
name: multi-select-ol08-r15
description: |
  Evaluate work order flags against predefined section inclusion rules using shared logic
---

# Section Inclusion and Duplication Rules

## Purpose
Delegate evaluation of work order flags against section inclusion policies to the shared atomic skill `evaluate-flags-for-section-inclusion`

## When to Use
During onboarding letter generation when determining required sections based on work order attributes

## Inputs / Expected Context
- Work order with attribute flags (cross_city_move, support_requested, normally_remote, cohort_training, company_equipment)
- Section inclusion policy rules mapping flags to required sections

## Workflow
[reuse skill: evaluate-flags-for-section-inclusion | when: evaluating section inclusion rules | provides: list of required section IDs]

## Verification
Confirm the generated list of required sections matches the output of `evaluate-flags-for-section-inclusion` and contains no duplicates

## Constraints / Guardrails
- Always require sections a (position/start date) and b (contact info)
- Strictly follow policy rules for section inclusion
- No duplicate sections allowed in final draft

## Output
List of required section IDs (a, b, c, d, e, f) with their corresponding fields populated from the work order, based on evaluated flag states and inclusion rules via reuse reference
