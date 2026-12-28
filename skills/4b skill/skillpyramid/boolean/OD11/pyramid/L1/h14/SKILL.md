---
name: OD-od11-h14
description: |
  Applies promotions based on order conditions, using a reusable "CNY 20 off" rule for store-brand items with subtotal ≥ CNY 200.
---

# OD-od11-h14: Order Promotion Logic

## Purpose
Applies promotions based on order conditions, using a reusable "CNY 20 off" rule for store-brand items with subtotal ≥ CNY 200.

## When to Use
- When the order meets any of the following conditions:
  1. **a (first order) AND d (subtotal ≥ CNY 200)** → "Double points"
  2. [reuse skill: cny-20-off-store-brand | when: d AND e | provides: CNY 20 off]
  3. **e (store-brand) AND f (Saturday/Sunday)** → "Free shipping"

## Inputs / Expected Context
- a: First order
- b: Membership status
- c: Order via app
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Order on Saturday/Sunday

## Workflow
1. Check if `a` (first order) is true and `d` (subtotal ≥ CNY 200) is true → Apply "Double points".
2. If not, check if the [reuse skill: cny-20-off-store-brand] condition (d AND e) is true → Apply "CNY 20 off".
3. If not, check if `e` (store-brand) is true and `f` (Saturday/Sunday) is true → Apply "Free shipping".
4. If none of the conditions are met, apply "No promotion".

## Verification
- Confirm the order meets the specific condition (a AND d, d AND e, or e AND f).
- Validate the reuse of the "CNY 20 off" promotion for store-brand items with subtotal ≥ CNY 200.

## Constraints / Guardrails
- The "CNY 20 off" promotion is applied only when both `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true.
- The "Double points" promotion takes precedence over "CNY 20 off".
- The "Free shipping" promotion is only applicable if the order is placed on Saturday/Sunday.

## Output
Applies "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the order's conditions.
