---
name: HT-ht09-h20
description: |
  Selects Hechuan Hotel as the default when conditions a, b, c are all false, leveraging the evaluate-first-true-condition-for-hotel skill to handle all conditions a-f in priority order.
---

# HT-ht09-h20: Default Hotel Selection

## Purpose
Selects Hechuan Hotel as the default when conditions a, b, c are false, using a centralized condition evaluation skill for consistency.

## When to Use
- When conditions a, b, c are all false
- When the default hotel selection logic is required
- When delegating to a centralized condition evaluation skill

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
[reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: hotel selection based on first true condition]
If no conditions are true, select Hechuan Hotel as the default.

## Verification
- Confirm the evaluate-first-true-condition-for-hotel skill correctly identifies the first true condition
- Verify the default hotel (Hechuan) is selected when all conditions are false
- Ensure consistency with the example where a, b, c were false and Hechuan was selected

## Constraints / Guardrails
- Delegates to evaluate-first-true-condition-for-hotel for condition evaluation
- Default hotel is only used when no conditions are true
- No conflicting conditions should exist in the input

## Output
- Hotel selection based on the first true condition (a-f) or Hechuan Hotel as default
