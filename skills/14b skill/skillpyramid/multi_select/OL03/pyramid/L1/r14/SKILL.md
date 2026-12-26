---
name: multi-select-ol03-r14
description: |
  Rule-based onboarding section selector using shared policy engine
---

# Rule-Based Section Selector (Delegated)

## Purpose
Determine required onboarding sections by delegating to the section selection rule engine, which maps employee facts to specific catalog entries.

## When to Use
When processing onboarding work orders that require selecting sections from the catalog based on employee attributes.

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
[reuse skill: section-selection-rule-engine | when: employee facts are available | provides: required section IDs]

## Verification
Confirm that the selected sections match the output of the section-selection-rule-engine for the given employee facts.

## Constraints / Guardrails
- Only include sections explicitly mandated by the rule engine
- Never assume section requirements based on section names or default assumptions
- Always validate against the five defined employee facts

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) determined by the rule engine's policy logic
