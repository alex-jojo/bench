---
name: HT-ht09-h05
description: |
  Determines the hotel by evaluating conditions a-f in priority order, delegating to a shared evaluation skill when conditions are checked sequentially.
---

# HT-ht09-h05: Hotel Selection via Condition Evaluation

## Purpose
Uses a shared skill to evaluate conditions a-f in order, selecting the hotel based on the first true condition or default.

## When to Use
- When hotel selection depends on sequential condition checks
- When conditions a-f need to be evaluated in priority order
- When the first true condition dictates the hotel choice

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
[reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: hotel selection based on first true condition]
- The shared skill evaluates conditions a-f in order, selecting the hotel according to the first true condition.
- If no conditions are true, the default hotel is used.

## Verification
- Confirm the shared skill correctly identifies the first true condition
- Verify the hotel is selected according to the condition's rule
- Ensure the default is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified order (a-f)
- Hotel selection must follow the condition's rule
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
- Hotel selection based on the first true condition (a-f) or default
