---
name: HT-ht09-h08
description: |
  Determines hotel selection by delegating to the evaluate-first-true-condition-for-hotel skill to check conditions a-f in priority order.
---

# HT-ht09-h08: Hotel Selection with Condition Evaluation

## Purpose
Delegates hotel selection to a condition-evaluation skill that checks a-f in order.

## When to Use
- When hotel selection depends on priority conditions a-f
- When conditions need to be checked in sequence
- When the first true condition determines the hotel

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: hotel selection]
2. The hotel is determined by the first true condition (a-f) or default.

## Verification
- Confirm the evaluate skill correctly identifies the first true condition
- Verify the hotel matches the condition's rule or default
- Ensure conditions are checked in the specified order

## Constraints / Guardrails
- Conditions must be checked in the specified priority order
- Hotel selection must follow the evaluate skill's logic
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
