---
name: condition-evaluation-order
description: |
  Defines the strict sequence for evaluating hotel selection conditions (a → b → c) to determine the correct hotel
---

# Condition Evaluation Order

## Purpose
Establishes the prioritized order for checking hotel selection conditions (a → b → c) to determine the correct hotel.

## When to Use
When selecting a hotel based on trip itinerary conditions, this order dictates which condition takes precedence.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation

## Workflow
1. Check if condition `a` (meeting before 09:00) is true
2. If `a` is false, check condition `b` (train intercity arrival)
3. If `b` is false, check condition `c` (three consecutive nights)
4. If all three are false, use the default hotel selection

## Verification
Confirm the hotel selection aligns with the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c)
- No condition can override the evaluation sequence
- Default selection only applies when all three conditions are false

## Output
The hotel selected based on the first true condition in the evaluation sequence
