---
name: condition-to-hotel-selector
description: |
  Evaluates sequential conditions to select a hotel based on the first true condition or default logic.
---

# Condition-to-Hotel Selector

## Purpose
Selects a hotel by evaluating conditions in a fixed order and applying the first true condition's mapping.

## When to Use
When conditions a, b, c must be evaluated sequentially to determine a hotel selection.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mapping rules for each condition

## Workflow
1. Check if condition `a` is true. If yes, select the hotel mapped to `a`.
2. If `a` is false, check if condition `b` is true. If yes, select the hotel mapped to `b`.
3. If `b` is false, check if condition `c` is true. If yes, select the hotel mapped to `c`.
4. If all three conditions are false, apply the default hotel selection logic.

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c.
- Default logic is only used when all three conditions are false.
- Must be paired with condition-specific hotel mappings for accurate results.

## Output
The hotel selected based on the first true condition or default logic.

[reuse skill: condition-to-hotel-selector | when: condition evaluation required | provides: sequential condition logic]
