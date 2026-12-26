---
name: OD-od04-h11
description: |
  Applies "Free shipping" promotion when order includes store-brand item (e) and placed on weekend (f).
---

# OD-od04-h11

## Purpose
Applies "Free shipping" promotion when order includes a store-brand item and was placed on a weekend.

## When to Use
When the order includes a store-brand item (e = true) and was placed on Saturday or Sunday (f = true), and no higher-priority promotions apply.

## Inputs / Expected Context
- e: Order includes store-brand item (true/false)
- f: Order placed on weekend (Saturday/Sunday, true/false)
- a: Customer's first order status (true/false)
- b: Membership status (true/false)
- c: Order placed via app (true/false)
- d: Subtotal meets threshold (true/false)

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a | provides: "Double points"]  
   Check if customer's first order (a) is true. If so, apply "Double points" promotion.
2. If a is false, check if membership (b) or app usage (c) applies for "CNY 20 off".
3. If neither applies, check if subtotal (d), store-brand item (e), or weekend placement (f) meets criteria for "Free shipping".
4. If none apply, default to "No promotion".

## Verification
Confirm "Free shipping" when e and f are true, and no higher-priority conditions (a, b, c, d) are met.

## Constraints / Guardrails
- Only applies when e and f are true and no higher-priority promotions are triggered.
- Delegates to FIRST_ORDER_PROMOTION for first-order checks.

## Output
"Free shipping" if e and f are true and no higher-priority promotions apply; otherwise, "No promotion".
