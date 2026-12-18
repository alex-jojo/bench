---
name: od-od05-h09
description: |
  Determines promotion for first-time members using standardized condition evaluation with reuse of shared logic
---

# Promotion Decision for New Members

## Purpose
Identify promotions for customers with no prior orders and membership status, using standardized condition evaluation.

## When to Use
When assessing promotions for first-time members (a=1 and b=1) with app-based orders.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `b` (boolean): Membership status
- `c` (boolean): Order placed via app
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
1. Check if `a=1` and `b=1` → If false, return "No promotion"
2. [reuse skill: condition-priority-evaluator | when: conditions a/d/f | provides: promotion logic]
3. Return the promotion label from condition-priority-evaluator

## Verification
Confirm promotion aligns with first true condition from a/d/f priority sequence and membership status requirements.

## Constraints / Guardrails
- Requires standard condition evaluation order from condition-priority-evaluator
- Membership status (b) must be explicitly verified
- Does not handle non-priority condition combinations (e.g., e OR f)

## Output
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
