---
name: default-qinglan-hotel-selection
description: |
  Select Qinglan Hotel as the fallback when all six conditions (a-f) are explicitly false.
---

# Default Qinglan Hotel Selection

## Purpose
Provide a reusable fallback operation to select Qinglan Hotel when none of the six conditions (a-f) are met in the evaluation sequence.

## When to Use
This skill is used as a final fallback when conditions (a-f) are all false and no higher-priority rules have been triggered.

## Inputs / Expected Context
- All six conditions (a-f) must be explicitly false.
- No other conditions in the evaluation sequence (a → b → c → default) have been triggered.

## Workflow
1. Verify all six conditions (a-f) are false through explicit evaluation.
2. Confirm no higher-priority conditions (a, b, c) have been triggered in the evaluation order.
3. [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default hotel selection]
   Select Qinglan Hotel as the default option.

## Verification
- Ensure all six conditions (a-f) are explicitly false.
- Confirm alignment with historical data where Qinglan Hotel was the correct label when all conditions were false.

## Constraints / Guardrails
- Only applicable when all six conditions (a-f) are false.
- Does not override higher-priority conditions that may have been evaluated earlier.
- Must be the last fallback in the evaluation sequence.

## Output
Qinglan Hotel is selected as the default option when all six conditions (a-f) are false.
