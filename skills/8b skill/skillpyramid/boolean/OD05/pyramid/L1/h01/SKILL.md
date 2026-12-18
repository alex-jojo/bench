---
name: od-od05-h01
description: |
  Determines promotion for first-time orders with store-brand items using condition priority evaluation.
---

# Promotion Decision for First-Time Orders

## Purpose
Apply promotions to first-time orders (a) that include store-brand items (e), using condition priority evaluation to select the correct promotion.

## When to Use
When assessing promotions for customers with their first order (a) and store-brand items (e), prioritizing condition evaluation order.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday
- `e` (boolean): Store-brand item included

## Workflow
[reuse skill: condition-priority-evaluator | when: a, d, f | provides: condition priority decision]
1. Apply the promotion label returned by the evaluator

## Verification
Confirm promotion matches the first true condition in the evaluation sequence (a → d → f).

## Constraints / Guardrails
- Condition priority is strictly a → d → f
- Store-brand item (e) affects promotions but doesn't override condition priority
- Does not handle condition combinations (e.g., `a AND b`)

## Output
The promotion label based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
