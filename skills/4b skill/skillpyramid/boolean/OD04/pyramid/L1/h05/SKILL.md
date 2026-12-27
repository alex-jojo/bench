---
name: OD-od04-h05
description: |
  Determines the promotion based on order conditions, leveraging a reusable first-order check.
---

# OD-od04-h05: Order Promotion Decision

## Purpose
Applies the correct promotion based on order conditions, leveraging a reusable first-order check.

## When to Use
When evaluating promotions for an order, specifically when the first-order condition (a) needs to be checked.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `b`: Membership status ("Member" or "Regular customer").
- `c`: Boolean indicating if the order was placed through the app.
- `d`: Subtotal value (CNY) before discounts and shipping.
- `e`: Boolean indicating if the order includes a store-brand item.
- `f`: Boolean indicating if the order was placed on Saturday or Sunday.

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a is true | provides: check if first order]
   - If the customer is a first-time orderer, apply "Double points" promotion.
2. If the above check returns false, evaluate the next condition (e.g., `c AND d` or `e AND f`).
3. If none of the conditions are met, apply the default "No promotion".

## Verification
Confirm the promotion is "Double points" when a = true. Validate that other conditions are evaluated only if the first-order check fails.

## Constraints / Guardrails
- Only applies "Double points" when a = true.
- Delegates other condition checks to specialized skills.
- Default "No promotion" is applied if all conditions are unmet.

## Output
"Double points" if the customer is a first-time orderer; otherwise, "No promotion" if none of the conditions are satisfied.
