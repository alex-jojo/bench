---
name: HT-ht09-h16
description: |
  Determines hotel selection based on the first true condition (a-f) using a shared evaluation logic.
---

# HT-ht09-h16: Hotel Selection with Condition Evaluation

## Purpose
Applies the shared condition-evaluation logic to determine the hotel based on the first true condition among a-f.

## When to Use
- When condition a is true (meeting before 09:00 on check-in day +1)
- When evaluating hotel selection with prioritized conditions
- When the first true condition determines the hotel

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
[reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f are evaluated | provides: first true condition determination]
1. Delegate condition evaluation to the shared skill
2. Use the result of the first true condition to select the corresponding hotel
3. If no conditions are true, apply the default hotel selection

## Verification
- Confirm the first true condition is correctly identified
- Verify the corresponding hotel is selected for that condition
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
