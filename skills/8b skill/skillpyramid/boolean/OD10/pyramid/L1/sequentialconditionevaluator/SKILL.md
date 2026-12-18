---
name: sequential-condition-evaluator
description: |
  Evaluates ordered conditions and applies the first true condition's promotion, defaulting to "No promotion" if none are met.
---

# Sequential Condition Evaluator

## Purpose
Determine the applicable promotion by evaluating conditions in a specified order, applying the first true condition's result and defaulting to "No promotion" if none are satisfied.

## When to Use
- When promotions depend on ordered condition checks
- When multiple conditions could apply but only the first true one matters
- When default behavior is required if no conditions are met

## Inputs / Expected Context
- Three ordered conditions (each using distinct facts a-f)
- A default promotion value
- The current state of facts (a-f) for the order

## Workflow
[reuse skill: sequential-condition-evaluator | when: evaluating ordered conditions | provides: sequential promotion selection with default]
1. Evaluate the first condition in the ordered sequence
2. If true, apply the associated promotion and stop evaluation
3. If false, proceed to the next condition in order
4. If all conditions are false, apply the default promotion

## Verification
- Confirm the first true condition's promotion is applied
- Validate the default is used when all conditions fail
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must use distinct facts
- Default must be specified for all condition combinations
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by the first true condition or the default
