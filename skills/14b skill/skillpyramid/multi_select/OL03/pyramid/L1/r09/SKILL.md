---
name: multi-select-ol03-r09
description: |
  Onboarding section selection using rule-based engine
---

# Onboarding Section Selection

## Purpose
Select required onboarding sections by delegating to the section-selection-rule-engine skill, which maps employee facts to policy-defined requirements.

## When to Use
When processing onboarding work orders to determine which sections must be added to the draft.

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
1. [reuse skill: section-selection-rule-engine | when: processing onboarding work order | provides: section selection based on employee facts]
2. Verify the output includes only sections explicitly mandated by policy (a, d, e, c, f) and excludes unlinked sections (x, y) unless policy requires them.

## Verification
Confirm the draft contains only sections explicitly required by the rule engine's policy, with no additions based on assumptions or unrelated triggers.

## Constraints / Guardrails
- Only include sections explicitly mandated by the rule engine
- Never assume section requirements based on section names or unverified patterns
- Always validate against the five defined employee facts

## Output
Array of required section IDs (e.g., ["a", "e", "d"]) determined by the rule engine's policy
