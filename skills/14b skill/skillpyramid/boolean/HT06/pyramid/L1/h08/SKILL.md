---
name: HT-ht06-h08
description: |
  Provisional Skill for Instance H08 with default hotel fallback reference
---

# Provisional Skill for Instance H08

## Purpose
Select appropriate hotel based on condition evaluation with fallback to Qinglan Hotel when all conditions are false

## When to Use
When evaluating hotel selection for a business trip itinerary with specific condition checks

## Inputs / Expected Context
- Evaluation of conditions a, c, d, b, e, f
- Historical feedback indicating Songting Hotel is incorrect for a AND f scenario

## Workflow
1. Evaluate conditions in order: a, c, d, b, e, f
2. If a AND f are true (meeting before 09:00 and group size ≥2), select hotel based on historical feedback (avoid Songting Hotel)
3. If all conditions are explicitly false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: fallback to Qinglan Hotel]
4. Verify selection against historical feedback patterns

## Verification
- Confirm condition evaluation order and results
- Validate hotel selection against historical feedback
- Ensure default fallback is only used when all conditions are false

## Constraints / Guardrails
- Default fallback only applicable when all conditions are explicitly false
- Historical feedback overrides default when specific condition combinations are met
- Must maintain order of condition evaluation as defined in task rules

## Output
Appropriate hotel selection based on condition evaluation and historical feedback
