---
name: HT-ht04-h10
description: |
  Delegates hotel selection to a centralized condition-evaluation skill, applying the first true condition or default when all are false.
---

# HT-ht04-h10: Hotel Selection with Condition Evaluation

## Purpose
Delegates hotel selection to a centralized condition-evaluation skill, applying the first true condition or default when all are false.

## When to Use
- When conditions a-f are evaluated in sequence for hotel selection
- When the default hotel is required when no conditions apply
- When the lead guest's visit details (e) and group size (f) influence the choice

## Inputs / Expected Context
- Conditions a, b, c, d, e, f as defined in the task
- Lead guest's visit status (e = true for first visit)
- Group size (f = true for ≥2 travelers)

## Workflow
1. [reuse skill: condition-evaluation-hotel-selection | when: conditions a-f | provides: hotel selection]
2. The result is used to determine the contract hotel

## Verification
- Confirm the first true condition in the sequence
- Validate that the selected hotel matches the condition's specified rule
- Verify that the default is applied when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition
- No conditions can override the evaluation order

## Output
- Hotel contract based on first true condition (a-f)
- Default hotel if all conditions are false
