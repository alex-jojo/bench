---
name: multi-select-ol03-r19
description: |
  Rule-based onboarding section selector using shared policy engine
---

# Rule-Based Section Selector (Provisional)

## Purpose
Determine required onboarding sections by applying the shared rule-based selection engine to employee facts, with specific focus on relocation support exclusion patterns.

## When to Use
When processing onboarding work orders with employee attributes that may trigger special exclusion rules for relocation support.

## Inputs / Expected Context
- Employee facts: 
  - support_requested (boolean)
  - cross_city_move (boolean)
  - company_equipment (boolean)
  - normally_remote (boolean)
  - cohort_training (boolean)

## Workflow
1. [reuse skill: section-selection-rule-engine | when: any employee facts | provides: required section mapping]
2. Verify that the rule engine excludes section e (Relocation support) when support_requested=true and cross_city_move=false
3. Confirm that other sections (a, d, x, y) are included based on the rule engine's output
4. Validate that section c (Training schedule) is excluded despite cohort_training=true if not mandated by the rule engine

## Verification
Check that the rule engine's output matches the observed trajectory where:
- Section e was excluded when cross_city_move=false
- Sections a, d, x, y were included despite some facts not explicitly linking to them
- Section c was excluded despite cohort_training=true

## Constraints / Guardrails
- Only apply the rule engine's output for section selection
- Specifically verify the exclusion pattern for section e
- Accept that some section inclusions may rely on unstated policy rules handled by the engine

## Output
Array of required section IDs validated against both the rule engine's output and the specific exclusion pattern for relocation support
