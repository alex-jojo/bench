---
name: OD-od05-h10
description: |
  Applies "Double points" promotion when the customer's first order (a) is true, with a check for weekend free shipping.
---

# Double Points on First Order

## Purpose
Provides "Double points" promotion for the customer's first order, with a check for weekend free shipping.

## When to Use
When the customer's first order (`a`) is true, and the order is placed on Saturday or Sunday (`f`).

## Inputs / Expected Context
- a: Customer's first order (`prior_completed_orders = 0`)
- f: Order placed on Saturday or Sunday (true/false)

## Workflow
1. Check if the customer's first order (`a`) is true.
2. If `a` is true, check if the order is placed on Saturday or Sunday (`f`).
3. If `f` is true, apply "Free shipping" promotion via [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping].
4. If `f` is false, apply "Double points" promotion.

## Verification
Confirm the customer's first order status (`a`) and order day (`f`) to ensure correct promotion application.

## Constraints / Guardrails
- Only applies "Double points" when `a` is true and `f` is false.
- Assumes `a` and `f` are correctly evaluated.
- Does not conflict with other promotions when `f` is true.

## Output
"Double points" promotion applied if `a` is true and `f` is false. "Free shipping" promotion applied if `f` is true.
