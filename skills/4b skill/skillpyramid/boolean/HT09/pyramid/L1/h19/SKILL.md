---
name: HT-ht09-h19
description: |
  Determines hotel selection based on the first true condition (a-f) using a shared evaluation process.
---

# HT-ht09-h19 - Hotel Selection via Condition Evaluation

## Purpose
Selects the hotel based on the first true condition (a-f) using a shared evaluation process.

## When to Use
- When hotel selection depends on condition priority
- When conditions a-f need to be checked in order
- When the first true condition dictates the hotel

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
[reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
[reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]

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
