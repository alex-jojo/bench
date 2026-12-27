---
name: OD-od05-h14
description: |
  Applies "CNY 20 off" promotion when order meets conditions d (subtotal ≥ 200) and e (store-brand item), with priority to weekend promotions.
---

# CNY 20 Off for Store-Brand Items

## Purpose
Applies "CNY 20 off" promotion for orders with store-brand items and sufficient subtotal, with weekend promotions taking precedence.

## When to Use
When the order has a merchandise subtotal ≥ CNY 200 (d = true) and includes a store-brand item (e = true), and the order is not placed on weekends (f = false).

## Inputs / Expected Context
- d: Merchandise subtotal ≥ CNY 200 (true/false)
- e: Order includes store-brand item (true/false)
- f: Order placed on Saturday/Sunday (true/false)

## Workflow
1. Check if the order is placed on Saturday or Sunday (f = true). If true, apply "Free shipping" via [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping].
2. If not a weekend order, check if the merchandise subtotal is ≥ CNY 200 (d = true) and includes a store-brand item (e = true). If both are true, apply "CNY 20 off".

## Verification
Confirm f is false for non-weekend orders, and verify d and e are true for "CNY 20 off" application.

## Constraints / Guardrails
- Prioritizes weekend promotions (f = true) over store-brand item conditions.
- Assumes f is correctly evaluated as true for weekends.
- Does not conflict with free-shipping-on-weekend skill.

## Output
"CNY 20 off" promotion applied when d and e are true and f is false. "Free shipping" applied when f is true.
