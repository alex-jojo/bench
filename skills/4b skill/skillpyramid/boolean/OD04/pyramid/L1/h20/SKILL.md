---
name: OD-od04-h20
description: |
  Applies "Free shipping" promotion when conditions c (app usage) and e (store-brand item) are met, after checking first-order status via FIRST_ORDER_PROMOTION.
---

# FREE SHIPPING PROMOTION

## Purpose
Applies "Free shipping" promotion when the order was placed via the app (c) and includes a store-brand item (e), after confirming first-order status (a) does not trigger "Double points".

## When to Use
When the customer's first order status (a) is false, and the order was placed via the app (c) and includes a store-brand item (e).

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- c: Order placed via the app
- e: Order includes a store-brand item
- Other facts (b, d, f) are used in subsequent conditions if this fails.

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points" promotion]
2. If "Double points" is not applied (a is false), check if the order was placed via the app (c) and includes a store-brand item (e).
3. If both c and e are true, apply "Free shipping" promotion.
4. If neither condition applies, delegate to subsequent conditions for "CNY 20 off" or "No promotion".

## Verification
Confirm "Free shipping" is applied only when a is false, c is true, and e is true. Validate against feedback where "No promotion" was incorrectly submitted.

## Constraints / Guardrails
- Only applies when a is false and c and e are true.
- Delegates to other promotions if conditions are not met.
- Does not override "Double points" promotion from FIRST_ORDER_PROMOTION.

## Output
"Free shipping" if a is false, c is true, and e is true; otherwise delegates to other promotions.
