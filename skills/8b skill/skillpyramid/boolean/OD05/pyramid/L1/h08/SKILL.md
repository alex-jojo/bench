---
name: od-od05-h08
description: |
  Determines promotion based on condition priority using a delegated evaluator.
---

# Order Promotion Resolver

## Purpose
Identify the applicable promotion by evaluating conditions in priority order using a shared evaluator.

## When to Use
When resolving promotions for orders with specific condition combinations, including first-time orders, subtotal thresholds, and weekend purchases.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
1. [reuse skill: condition-priority-evaluator | when: a, d, f | provides: promotion priority logic]
2. Use the evaluator's output to determine the promotion label
3. If feedback indicates "Double points" is incorrect, re-evaluate conditions with the evaluator

## Verification
Confirm the promotion matches the evaluator's output for the given conditions.

## Constraints / Guardrails
- Relies on the condition-priority-evaluator for condition ordering
- Does not handle condition combinations (e.g., `a AND b`)
- Feedback must be processed through the evaluator's logic

## Output
The promotion label based on condition priority: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
