---
name: OD-od05-h18
description: |
  Applies "CNY 20 off" promotion when subtotal meets condition d, with integrated reuse of free-shipping-on-weekend for weekend orders.
---

# CNY 20 Off Promotion

## Purpose
Applies "CNY 20 off" promotion when subtotal meets condition d, with integrated reuse of free-shipping-on-weekend for weekend orders.

## When to Use
When the order meets **d (subtotal ≥ CNY 200)**, or when **f (Saturday/Sunday)** is true and "Free shipping" applies.

## Inputs / Expected Context
- d: Subtotal ≥ CNY 200 (true/false)
- e: Order includes store-brand item (true/false)
- f: Order placed on Saturday/Sunday (true/false)

## Workflow
1. Check if **d (subtotal ≥ CNY 200)** is true. If true, apply "CNY 20 off".
2. Else, check if **e (store-brand item)** is true. If true, apply the promotion.
3. Else, check if **f (Saturday/Sunday)** is true. If true, apply "Free shipping" via [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping].
4. Else, apply "No promotion".

## Verification
Confirm the order meets condition d first, then check e and f in sequence. Ensure "Free shipping" is applied when f is true.

## Constraints / Guardrails
- "CNY 20 off" takes precedence over other promotions.
- Free shipping applies only when f is true and not conflicting with other promotions.
- Assumes f is correctly evaluated as true for weekends.

## Output
"CNY 20 off" promotion applied when subtotal meets d, or "Free shipping" when order is placed on weekend (f = true).
