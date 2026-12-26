---
name: HT-ht09-h04
description: |
  Determines hotel selection by delegating to the evaluate-first-true-condition-for-hotel skill, which checks conditions a-f in priority order.
---

# Evaluate Hotel Selection via Condition Priority

## Purpose
Delegates hotel selection to a centralized condition-evaluation skill that checks a-f in priority order.

## When to Use
- When hotel selection depends on prioritized condition checks
- When conditions a-f need to be evaluated in sequence
- When the first true condition dictates the hotel

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: first true condition evaluation]
2. The skill returns the hotel based on the first true condition (a-f) or default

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
