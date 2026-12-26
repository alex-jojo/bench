---
name: HT-ht09-h09
description: |
  Selects Hechuan Hotel when the lead guest arrives by train (condition b is true), delegating to the condition evaluation skill.
---

# Hechuan Hotel Selection

## Purpose
Selects Hechuan Hotel when the lead guest arrives by train (condition b is true) by delegating to the condition evaluation skill.

## When to Use
- When the lead guest arrives by train (condition b is true)
- When the hotel selection depends on evaluating conditions a-f in order

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. Check if condition b (train arrival) is true.
2. [reuse skill: evaluate-first-true-condition-for-hotel | when: condition b is true | provides: hotel selection]
3. The evaluate skill processes conditions a-f in order, selecting the first true condition's hotel or default.

## Verification
- Confirm condition b is true before delegating.
- Verify the evaluate skill correctly identifies the first true condition.
- Ensure Hechuan Hotel is selected when condition b is true.

## Constraints / Guardrails
- Only delegate when condition b is true.
- Evaluate skill must process conditions in the specified order.
- Default hotel is used if no conditions are true.

## Output
- Hechuan Hotel when condition b is true, or the result from the evaluate skill.
