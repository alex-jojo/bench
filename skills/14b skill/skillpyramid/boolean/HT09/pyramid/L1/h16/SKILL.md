---
name: HT-ht09-h16
description: |
  **Hotel Selection with Condition Evaluation and Exclusion Rule**
---

# HT-ht09-h16 Hotel Selection with Condition Evaluation

## Purpose
Determine the correct hotel by evaluating conditions in sequence and applying exclusion rules for specific conditions.

## When to Use
When selecting a hotel based on ordered logical conditions, with special exclusion rules for condition **a**.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to conditions (external to this skill)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
2. If the first true condition is **a**, exclude **Songting Hotel**.
3. Use the hotel selection rules mapped to the first true condition to determine the final hotel.

## Verification
Confirm that:
- The shared skill identifies the first true condition in the sequence [a, e AND d, b, c, default].
- **Songting Hotel** is excluded when **a** is true.
- The final hotel selection aligns with the mapped rules for the first true condition.

## Constraints / Guardrails
- Exclusion of **Songting Hotel** applies only when **a** is true.
- Requires external mapping between conditions and hotels.
- Does not handle hotel selection directly—only applies exclusion rules based on conditions.

## Output
The correct hotel selection, with **Songting Hotel** excluded if condition **a** is true.
