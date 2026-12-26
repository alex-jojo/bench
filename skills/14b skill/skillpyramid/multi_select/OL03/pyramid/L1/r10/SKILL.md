---
name: multi-select-ol03-r10
description: |
  Provisional Skill using rule-based section selection engine
---

# Provisional Skill with Rule Engine Delegation

## Purpose
Apply policy-defined rules to determine required onboarding sections while acknowledging limitations in current evidence

## When to Use
During onboarding work order processing when selecting required sections from the catalog, with awareness of potential policy gaps

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
[reuse skill: section-selection-rule-engine | when: processing onboarding work orders | provides: required section mapping]

## Verification
Confirm that all required sections are included based on the rule engine's output and that no sections are added without explicit policy justification

## Constraints / Guardrails
- Never assume section requirements based on section names alone
- Only include sections explicitly mandated by the rule engine's policy
- Always verify against the five defined employee facts
- Acknowledge that current evidence may not fully align with rule engine outputs (e.g., section d inclusion when company_equipment is false)

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) that must be added to the onboarding draft, as determined by the rule engine
