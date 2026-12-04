---
name: evaluate-conditions-for-hotel-selection
description: |
  Reusable evaluation logic to determine the contract hotel by sequentially checking conditions a-f and selecting the first true condition.
---

# Evaluate Conditions for Hotel Selection

## Purpose
Provide a standardized process to assess business trip conditions and map them to the correct hotel label based on predefined rules.

## When to Use
When determining the contract hotel for a business trip itinerary, after gathering all six conditions (a-f) and their truth values.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Predefined condition-to-hotel mappings (specific to each instance)
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: condition evaluation | provides: hotel selection logic]

## Verification
Confirm that the evaluation follows the strict order a→b→c→d→e→f and stops at the first true condition. Validate that the selected hotel matches the predefined mapping for that condition.

## Constraints / Guardrails
- This skill assumes condition-to-hotel mappings are defined separately for each instance
- Does not handle actual hotel booking or validation of travel details
- Requires all six conditions to be explicitly evaluated in sequence
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the first true condition or the default value.
