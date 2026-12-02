---
name: HT-ht09-h12
description: |
  Determines the contract hotel based on the first true condition (a-f) using a reusable condition evaluator.
---

# HT-ht09-h12: Hotel Selection via Condition Evaluation

## Purpose
Selects the contract hotel by evaluating conditions a-f in priority order using a shared condition evaluator.

## When to Use
- When hotel selection depends on multiple prioritized conditions
- When the first true condition among a-f determines the hotel
- When the evaluation logic is shared across multiple skills

## Inputs / Expected Context
- Conditions a-f (boolean values)
- Hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Reuse reference to condition evaluator skill

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel | when: conditions a-f | provides: first true condition]
2. Use the result of the condition evaluator to select the corresponding hotel
3. If condition b (train arrival) is the first true condition, select Yunbo Hotel
4. Apply other condition-specific rules as defined in the evaluator

## Verification
- Confirm the condition evaluator correctly identifies the first true condition
- Validate the hotel selection matches the rule for the identified condition
- Ensure the default hotel is used when no conditions are true

## Constraints / Guardrails
- Conditions must be checked in the specified priority order (a-b-c-d-e-f)
- Hotel selection must follow the rule associated with the first true condition
- Default hotel must be used when all conditions are false
- No conflicting condition rules should exist in the evaluation

## Output
- Hotel selection based on the first true condition (a-f) or default
