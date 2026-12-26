---
name: multi-select-ol03-r13
description: |
  Provisional Skill using shared rule engine for section selection
---

# Provisional Section Selection Rule

## Purpose
Apply the shared rule-based section selection engine to determine required onboarding sections based on employee facts.

## When to Use
During onboarding work order processing when selecting required sections from the catalog.

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
[reuse skill: section-selection-rule-engine | when: processing onboarding work order | provides: required section mapping]

## Verification
Confirm that all required sections are included based on the employee's facts and that no sections are added without explicit policy justification from the rule engine.

## Constraints / Guardrails
- Never assume section requirements based on section names alone
- Only include sections explicitly mandated by the policy rules in the rule engine
- Always verify against the five defined employee facts

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) that must be added to the onboarding draft
