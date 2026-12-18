---
name: od-od05-h02
description: |
  Determines promotions for first-time customers (a) using shared condition-priority logic
---

# Promotion Decision for First Orders

## Purpose
Identify promotions for first-time customers (a) using shared condition-priority logic from condition-priority-evaluator.

## When to Use
When assessing promotions for customers with `a` true, leveraging [reuse skill: condition-priority-evaluator | when: conditions a/d/f | provides: promotion logic]

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
1. [reuse skill: condition-priority-evaluator | when: conditions a/d/f | provides: promotion logic]
2. Return the evaluator's result as the promotion label

## Verification
Confirm promotion matches the evaluator's result when `a` is true.

## Constraints / Guardrails
- Only valid when `a` is true
- Relies on condition-priority-evaluator's strict a → d → f order
- Does not handle condition combinations (e.g., `a AND b`)

## Output
The promotion label based on condition priority: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
