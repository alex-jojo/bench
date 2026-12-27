---
name: OD-od10-h15
description: |
  A specific case of the sequential condition evaluator applied to a first-order member scenario, delegating to the general framework.
---

# OD-od10-h15

## Purpose
A specific application of the sequential condition evaluator for first-order member promotions, delegating to the general framework.

## When to Use
- When evaluating promotions for first-time orders with membership status
- When the first condition is a (first order) and b (member)
- When the general framework is used to handle other conditions

## Inputs / Expected Context
- Three conditions, each combining two unique facts with AND logic
- A default promotion value
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: sequential-condition-evaluator | when: a and b | provides: promotion evaluation]
1. Evaluate the first condition (a and b) using the framework
2. If true, apply "Double points" promotion
3. If false, evaluate the next condition (e.g., d and e)
4. If true, apply corresponding promotion
5. If false, evaluate the third condition (e.g., c and f)
6. If all false, apply default "No promotion"

## Verification
- Confirm the first true condition in the sequence
- Validate that all six facts are used exactly once
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Conditions must use two distinct facts each with AND logic
- All six facts must be used exactly once across conditions
- Conditions must be evaluated in the specified order
- Default promotion applies only when all conditions are false

## Output
The promotion applied based on the first true condition in the sequence, or the default promotion if none are true.
