---
name: condition-priority-evaluator
description: |
  Evaluates promotion eligibility using a shared condition priority logic with reuse reference
---

# Condition Priority Evaluator

## Purpose
Evaluate conditions in the order of a, d, f to determine the applicable promotion using shared logic.

## When to Use
When assessing promotions based on the priority of first order, subtotal threshold, or weekend purchase.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
[reuse skill: condition-priority-evaluator | when: conditions a/d/f | provides: promotion logic]
1. Check if `a` is true → Apply "Double points"
2. If `a` is false, check if `d` is true → Apply "CNY 20 off"
3. If `d` is false, check if `f` is true → Apply "Free shipping"
4. If all conditions are false → Default to "No promotion"

## Verification
Confirm the promotion matches the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Conditions must be evaluated in strict order: a → d → f
- Default applies only when all conditions are false
- Does not handle condition combinations (e.g., `a AND b`)

## Output
The promotion label based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
