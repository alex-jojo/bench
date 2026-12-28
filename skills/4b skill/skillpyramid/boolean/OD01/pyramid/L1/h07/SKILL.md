---
name: OD-od01-h07
description: |
  Determines promotion based on first order, store-brand item, or Saturday order conditions.
---

# OD-od01-h07 Promotion Logic

## Purpose
Applies promotions based on first order status, store-brand item, or Saturday order conditions.

## When to Use
When evaluating promotions for an order, check if the first order (a) and app usage (c) are true, or if a store-brand item (e) or Saturday (f) are true.

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)
- e: Store-brand item (true/false)
- f: Saturday order (true/false)

## Workflow
1. [reuse skill: double-points-first-order-app | when: a AND c | provides: Double points promotion]
2. If the above condition is false, check if a store-brand item (e) is true. If true, apply "Double points".
3. If the above condition is false, check if the order is on Saturday (f). If true, apply "Free shipping".
4. If none of the above conditions are true, apply "No promotion".

## Verification
Confirm the promotion by checking the first order status (a), app usage (c), store-brand item (e), and day of the week (f) in the order details.

## Constraints / Guardrails
- The reuse reference to double-points-first-order-app only applies when both a and c are true.
- Other conditions (e and f) are evaluated only if the first condition fails.
- Assumes the order context includes the a, c, e, and f facts.

## Output
Applies "Double points", "Free shipping", or "No promotion" based on the first true condition (a AND c, e, or f).
