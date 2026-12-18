---
name: od-od05-h16
description: |
  Determines promotion by evaluating conditions a (first order), d (subtotal ≥200), and f (weekend) in priority order using a reusable condition evaluator.
---

# Order Promotion Evaluator

## Purpose
Selects the applicable promotion by evaluating conditions in priority order using a shared condition evaluation skill.

## When to Use
When determining promotions based on first order status, subtotal thresholds, or weekend purchases.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday
- `default_promotion` (string): Default promotion if no conditions are met

## Workflow
1. [reuse skill: condition-priority-evaluator | when: conditions a/d/f are evaluated | provides: promotion priority logic]
2. The evaluator checks conditions in order: a → d → f
3. Returns the promotion associated with the first true condition
4. If all conditions are false, returns the default_promotion

## Verification
Confirm the promotion matches the first true condition in the evaluation sequence as determined by the shared evaluator.

## Constraints / Guardrails
- Relies on the condition-priority-evaluator to maintain strict evaluation order
- Default promotion only applies when all conditions are false
- Does not handle condition combinations (e.g., `a AND b`)

## Output
The promotion label based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
