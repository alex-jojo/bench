---
name: od-od05-h19
description: |
  Determines promotion based on condition priority evaluation using the shared condition-priority-evaluator skill.
---

# Promotion Decision Maker

## Purpose
Evaluate promotions by prioritizing conditions (a, d, f) and applying defaults via the shared condition-priority-evaluator skill.

## When to Use
When determining promotions based on first-order status, subtotal thresholds, or weekend purchases, leveraging shared condition evaluation logic.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
[reuse skill: condition-priority-evaluator | when: a, d, f | provides: promotion decision]
1. Evaluate conditions in priority order (a → d → f) using shared logic
2. Return promotion label from evaluator output

## Verification
Confirm promotion matches the first true condition in the evaluation sequence or defaults to "No promotion" via the shared evaluator.

## Constraints / Guardrails
- Relies on condition-priority-evaluator for core logic
- Default applies only when all conditions are false
- Does not handle condition combinations (e.g., `a AND b`)

## Output
The promotion label based on condition priority: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
