---
name: od-od05-h05
description: |
  Applies "Free shipping" promotion when condition-priority-evaluator returns "Free shipping".
---

# Free Shipping on Weekends

## Purpose
Apply "Free shipping" promotion when the condition-priority-evaluator determines the promotion is "Free shipping".

## When to Use
When assessing promotions based on weekend purchase (fact f), with priority given to first-order (a), subtotal (d), and weekend (f) conditions.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday

## Workflow
[reuse skill: condition-priority-evaluator | when: evaluate conditions | provides: promotion decision]
1. Retrieve promotion decision from condition-priority-evaluator
2. If the decision is "Free shipping", apply it as the promotion

## Verification
Confirm the promotion matches the first true condition in the evaluation sequence, with "Free shipping" applied only when a and d are false.

## Constraints / Guardrails
- Relies on condition-priority-evaluator to enforce a → d → f evaluation order
- Does not handle condition combinations (e.g., `a AND b`)
- Requires all three conditions (a, d, f) to be evaluated in sequence

## Output
The promotion label "Free shipping" when conditions a and d are false and f is true.
