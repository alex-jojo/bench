---
name: OD-od01-h14
description: |
  Applies "Free shipping" promotion when order is placed on weekend (f), with fallback to other promotions if conditions change.
---

# Free Shipping for Weekend Orders

## Purpose
Applies free shipping promotion when the order is placed on a weekend (Saturday or Sunday).

## When to Use
When the order was placed on a weekend (f = true), or when other conditions (a, c, e, d) are true but weekend order (f) is the first true condition.

## Inputs / Expected Context
- f: Order placed on weekend (true/false)
- a: First order (true/false)
- c: Order placed via app (true/false)
- e: Order includes store-brand item (true/false)
- d: Subtotal ≥ CNY 200 (true/false)

## Workflow
1. Check if the order was placed on a weekend (f). If true, apply "Free shipping".
2. If f is false, check if a and c are true. If so, apply [reuse skill: double-points-first-order-app | when: a and c | provides: double points].
3. If neither f nor a/c is true, check e or d. If true, apply "CNY 20 off".
4. If all conditions are false, apply "No promotion".

## Verification
Confirm promotion by checking the order's placement day (f), first-order status (a), app usage (c), and item/subtotal details (e/d).

## Constraints / Guardrails
- Prioritizes weekend orders (f) as the first true condition.
- Only applies "Free shipping" when f is true and no higher-priority conditions override it.
- Assumes the order context includes all relevant facts (a, c, e, d, f).

## Output
"Free shipping" promotion applied when order is placed on weekend (f), or "Double points" when a and c are true, or "CNY 20 off" when e/d is true, or "No promotion" otherwise.
