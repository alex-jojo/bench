---
name: ht-ht06-h19
description: |
  Determine hotel selection based on condition priority with fallback to Qinglan Hotel
---

# Hotel Selection with Condition Priority and Fallback

## Purpose
Select the appropriate hotel by evaluating condition priority (d overrides a when both true) and using Qinglan Hotel as the final fallback when all conditions are false

## When to Use
When evaluating hotel selection for a business trip with specific condition overrides and fallback requirements

## Inputs / Expected Context
- Evaluation of conditions a, c, d, b, e, f
- Observation of meeting times, arrival times, visit status, and group size
- Historical submission data showing condition conflicts

## Workflow
1. Evaluate conditions in order: check if d (late arrival) is true and overrides a (early meeting) when both are true
2. If no conditions are met (all six conditions a, c, d, b, e, f are false):
   [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel fallback]
3. For unresolved condition conflicts, use instance-specific guidance where d takes precedence over a

## Verification
- Confirm condition evaluation order and override logic
- Validate that fallback is only used when all conditions are explicitly false
- Check that historical submission conflicts align with current condition priorities

## Constraints / Guardrails
- Only apply d override when both a and d are true
- Fallback to Qinglan Hotel only when all conditions are explicitly false
- Do not assume condition truth values without explicit evaluation

## Output
Appropriate hotel selection based on condition evaluation (Yunbo Hotel for a, Qinglan Hotel for fallback)
