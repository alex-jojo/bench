---
name: OD-od01-h03
description: |
  Determines the promotion based on order conditions, prioritizing the first true condition.
---

# Order Promotion Determination

## Purpose
Evaluates order conditions to apply the appropriate promotion, prioritizing the first true condition.

## When to Use
When assessing promotions for an order, check conditions in order of priority: first order via app, then subtotal and store-brand item, then order day.

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)
- d: Subtotal ≥ CNY 200 (true/false)
- e: Store-brand item (true/false)
- f: Order day is Saturday/Sunday (true/false)

## Workflow
1. [reuse skill: double-points-first-order-app | when: a and c | provides: Double points]
2. Check if d and e are true. If so, apply "CNY 20 off".
3. Check if f is true. If so, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Verification
Confirm the promotion by checking the order's a, c, d, e, and f facts. Ensure the first true condition is prioritized.

## Constraints / Guardrails
- Only applies the "Double points" promotion when a and c are true.
- Subsequent conditions (d and e, f) are only checked if the first condition is false.
- Assumes the order context includes all relevant facts (a, c, d, e, f).

## Output
Applies "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the first true condition in order.
