---
name: default-hotel-selection-when-all-conditions-false
description: |
  Select Qinglan Hotel as the fallback when no other conditions are met
---

# Default Hotel Selection Fallback

## Purpose
Provide the default hotel selection mechanism when all evaluation conditions (a, c, d, b, e, f) are false

## When to Use
When none of the task-specific conditions (a, c, d, b, e, f) are true and the hotel selection requires a fallback option

## Inputs / Expected Context
- Evaluation of all six conditions (a, c, d, b, e, f) having been explicitly determined as false
- No other hotel selection rules have been triggered

## Workflow
1. Confirm that conditions a, c, d, b, e, and f are all false
2. Return Qinglan Hotel as the default selection

## Verification
- Confirm that all six conditions were explicitly evaluated and found false
- Ensure no other hotel selection rules were triggered in the evaluation sequence

## Constraints / Guardrails
- Only applicable when all other conditions have been explicitly evaluated and found false
- Cannot override any condition that would have been triggered earlier in the evaluation sequence

## Output
Qinglan Hotel
