---
name: standardized-condition-evaluation
description: |
  Evaluate conditions a-f in priority order and select the first true condition's mapped hotel or default.
---

# Standardized Condition Evaluation

## Purpose
Provide a reusable evaluation framework to determine the contract hotel by sequentially checking conditions a→b→c→d→e→f and selecting the first true condition's mapped hotel.

## When to Use
When evaluating business trip conditions (a-f) to determine the contract hotel, after gathering all six condition truth values, predefined condition-to-hotel mappings, and a default hotel label.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Predefined condition-to-hotel mappings (specific to each instance)
- Default hotel label as fallback

## Workflow
1. Check condition a. If true, return the mapped hotel.
2. If a is false, check condition b. If true, return the mapped hotel.
3. If b is false, check condition c. If true, return the mapped hotel.
4. If c is false, check condition d. If true, return the mapped hotel.
5. If d is false, check condition e. If true, return the mapped hotel.
6. If e is false, check condition f. If true, return the mapped hotel.
7. If all conditions are false, return the default hotel label.

## Verification
Confirm the evaluation strictly follows the a→b→c→d→e→f order and stops at the first true condition. Validate that the selected hotel matches the predefined mapping for that condition.

## Constraints / Guardrails
- Assumes condition-to-hotel mappings are defined externally for each instance
- Does not handle actual hotel booking or travel validation
- Requires all six conditions to be explicitly evaluated in sequence
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the first true condition or the default value.
