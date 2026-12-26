---
name: HT-ht06-h18
description: |
  **Provisional Skill for Instance H18** with default fallback mechanism
---

# Provisional Skill for Instance H18

## Purpose
Rule out Yunbo Hotel when b = true and d = false, with fallback to Qinglan Hotel when all conditions are false

## When to Use
When evaluating hotel selection for a business trip where:
- The lead guest’s final intercity leg is a train (b = true)
- Arrival time is before 22:00 on the check-in date (d = false)
- Or when all evaluation conditions (a, c, d, b, e, f) are false

## Inputs / Expected Context
- Evaluation of conditions a, c, d, b, e, f
- Observation of hotel selection rules not being triggered by other conditions

## Workflow
1. Confirm b = true (train) and d = false (arrival before 22:00) to rule out Yunbo Hotel
2. If all conditions (a, c, d, b, e, f) are explicitly false:
   [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel selection]

## Verification
- Confirm Yunbo Hotel is excluded when b = true and d = false
- Validate that the default hotel selection is applied only when all conditions are false

## Constraints / Guardrails
- Only applicable when b = true and d = false for Yunbo Hotel exclusion
- Default fallback only triggers when all conditions are explicitly evaluated as false
- Cannot override condition-specific hotel mappings

## Output
Hotel selection decision (either exclusion of Yunbo Hotel or fallback to Qinglan Hotel)
