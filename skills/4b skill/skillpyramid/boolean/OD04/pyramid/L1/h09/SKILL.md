---
name: OD-od04-h09
description: |
  Applies promotion based on first-order status (a) and other conditions. Uses FIRST_ORDER_PROMOTION for a = true.
---

# OD-od04-h09

## Purpose
Applies promotion rules prioritizing first-order status (a) and delegates to specialized skills for other conditions.

## When to Use
When evaluating promotions for an order, first check if the customer's first order (a) is true. If not, check subtotal (d) or day of week (f).

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status
- c: App usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Order placed on weekend

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points"]
2. If the above does not apply, check if the subtotal exceeds CNY 200 (d) or the order is on Saturday/Sunday (f).
3. Apply "CNY 20 off" for d = true, "Free shipping" for f = true.
4. Default to "No promotion" if none apply.

## Verification
Confirm "Double points" is applied when a = true. Validate feedback where "CNY 20 off" was incorrectly submitted.

## Constraints / Guardrails
- Only applies FIRST_ORDER_PROMOTION when a = true; does not evaluate other conditions.
- Delegates to other skills for remaining conditions.

## Output
"Double points" if a = true; otherwise, "CNY 20 off", "Free shipping", or "No promotion" based on subsequent conditions.
