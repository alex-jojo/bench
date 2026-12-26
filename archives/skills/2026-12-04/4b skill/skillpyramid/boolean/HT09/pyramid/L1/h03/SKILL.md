---
name: HT-ht09-h03
description: |
  Determines the hotel by delegating to the evaluate-first-true-condition-for-hotel skill to select based on priority conditions.
---

# HT-ht09-h03: Hotel Selection via Condition Evaluation

## Purpose
Uses the evaluate-first-true-condition-for-hotel skill to determine the hotel based on priority conditions.

## When to Use
- When hotel selection depends on evaluating conditions a-f in order
- When the first true condition dictates the hotel choice

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
[reuse skill: evaluate-first-true-condition-for-hotel | when: evaluating hotel based on conditions a-f | provides: hotel selection via first true condition]
The hotel is selected based on the first true condition among a-f, with Hechuan Hotel as the default when no conditions are met.

## Verification
- Confirm the evaluate-first-true-condition-for-hotel skill is correctly invoked
- Verify the hotel matches the first true condition's rule
- Ensure Hechuan Hotel is used as default when no conditions apply

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Hotel selection must follow the evaluate skill's logic
- Default must be used when no conditions are true
- No conflicting conditions should exist

## Output
Hotel selection based on the first true condition (a-f) or default (Hechuan Hotel)
