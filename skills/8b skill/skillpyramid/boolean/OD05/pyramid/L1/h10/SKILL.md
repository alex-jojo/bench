---
name: od-od05-h10
description: |
  Determines promotion for first-time customers using condition-priority-evaluator.
---

# OD-od05-h10: First Order Promotion

## Purpose
Apply "Double points" promotion when the customer has no prior completed orders, using condition-priority-evaluator.

## When to Use
When assessing promotions for customers with no prior completed orders (`a = true`).

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
[reuse skill: condition-priority-evaluator | when: a = true | provides: promotion decision]
1. Trigger condition-priority-evaluator with inputs `a`, `d`, and `f`
2. Return the promotion label from the evaluator's output

## Verification
Confirm the promotion matches the first true condition in the evaluation sequence, with "Double points" applied when `a` is true.

## Constraints / Guardrails
- Relies on condition-priority-evaluator for condition ordering
- Only applicable when `a` is true
- Does not handle condition combinations (e.g., `a AND b`)

## Output
The promotion label based on condition priority: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
