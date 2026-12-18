---
name: od-od10-h15
description: |
  Determines promotion for first-time orders using sequential condition evaluation with a shared evaluator
---

# First-Time Order Promotion

## Purpose
Apply "Double points" promotion for first-time orders, using a shared sequential condition evaluator for condition checks.

## When to Use
- When determining promotions for customers with zero prior orders
- When first-order status (a) should override other conditions
- When default behavior is required if no conditions are met

## Inputs / Expected Context
- Fact a (first order) status
- Fact d (subtotal ≥200) status
- Fact f (Saturday/Sunday) status
- Default promotion value ("No promotion")

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: a, d, f are evaluated | provides: ordered condition evaluation]
2. Apply the promotion result from the SequentialConditionEvaluator

## Verification
- Confirm "Double points" is applied when a is true
- Validate sequential evaluation of d and f when a is false
- Ensure default "No promotion" is used when all conditions fail

## Constraints / Guardrails
- Requires explicit condition ordering
- Each condition must use distinct facts
- Default must be specified for all condition combinations
- Cannot handle conditions with overlapping fact usage

## Output
The promotion label determined by the first true condition or the default
