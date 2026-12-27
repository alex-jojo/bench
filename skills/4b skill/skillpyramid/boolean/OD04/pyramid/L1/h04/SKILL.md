---
name: OD-od04-h04
description: |
  Applies promotions based on order conditions, prioritizing first-order checks and member status.
---

# Key Facts from the Order

## Purpose
Applies promotions based on order conditions, prioritizing first-order checks and member status.

## When to Use
When evaluating promotions for an order, check first-order status (a) and member status (b) in sequence.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer.
- `b`: Boolean indicating if the customer is a member.
- `d`: Boolean indicating if subtotal ≥ CNY 200.
- `e`: Boolean indicating if store-brand item is included.
- `c`: Boolean indicating if order was placed via app.
- `f`: Boolean indicating if order was placed on weekend.

## Workflow
1. Check if the customer is a first-time orderer (a = true).
   - [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
2. If not, check if the customer is a member (b = true).
3. If not, check if subtotal ≥ CNY 200 (d = true) and store-brand item (e = true).
4. If not, check if order was placed via app (c = true) or weekend (f = true).
5. If none apply, apply "No promotion".

## Verification
Confirm "Double points" is applied when a = true. Validate member status (b) and other conditions are checked in order.

## Constraints / Guardrails
- Only applies "Double points" when a = true.
- Does not override other conditions (b, d, e, c, f) once a = false.
- Assumes other skills handle remaining conditions.

## Output
"Double points" if a = true; otherwise, applies "CNY 20 off", "Free shipping", or "No promotion" based on remaining conditions.
