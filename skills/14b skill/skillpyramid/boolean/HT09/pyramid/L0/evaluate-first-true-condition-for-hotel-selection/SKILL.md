---
name: evaluate-first-true-condition-for-hotel-selection
description: |
  Evaluate conditions in a specific order to determine the hotel selection rule.
---

# Evaluate First True Condition for Hotel Selection

## Purpose
Identify the first true condition from a predefined sequence [a, e AND d, b, c, default] to determine which hotel selection rule applies.

## When to Use
When selecting a hotel based on ordered logical conditions (a, e AND d, b, c, etc.) that must be evaluated sequentially.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence of conditions
- Hotel selection rules mapped to conditions

## Workflow
1. Check if condition a (meeting starts before 09:00) is true
2. If false, check if condition e AND d (first visit + arrival after 22:00) is true
3. If false, check if condition b (train arrival) is true
4. If false, check if condition c (≥3 consecutive nights) is true
5. If all false, use default condition
6. Return the first true condition identifier

## Verification
Confirm that conditions are evaluated in the exact sequence [a, e AND d, b, c, default] and that the first true condition is identified correctly.

## Constraints / Guardrails
- Evaluation order must be strictly followed
- Does not select a hotel - only identifies the applicable condition
- Requires complete condition set (a-f) to be available

## Output
The identifier of the first true condition in the sequence [a, e AND d, b, c, default]

[reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation sequence | provides: condition prioritization logic]
