---
name: od-od05-h17
description: |
  Determines the promotion by delegating to the condition-priority-evaluator for condition ordering and selection.
---

# Promotion Decision for First Order, Subtotal, or Weekend

## Purpose
Determine the applicable promotion by reusing the condition-priority-evaluator for condition ordering and selection.

## When to Use
When assessing promotions for customers with combinations of first-order status, subtotal thresholds, or weekend purchases.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
1. [reuse skill: condition-priority-evaluator | when: a, d, f | provides: promotion priority]
2. Return the promotion label from the condition-priority-evaluator's evaluation

## Verification
Confirm the promotion matches the condition-priority-evaluator's output for the given conditions.

## Constraints / Guardrails
- Relies entirely on condition-priority-evaluator for condition ordering and promotion selection
- Assumes condition-priority-evaluator is correctly implemented
- Does not handle additional context-specific logic

## Output
The promotion label based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
