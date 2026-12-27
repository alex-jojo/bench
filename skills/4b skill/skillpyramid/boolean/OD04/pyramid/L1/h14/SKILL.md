---
name: OD-od04-h14
description: |
  Applies "Double points" promotion based on first-time order status or merchandise subtotal.
---

# Check First Order or Subtotal for Double Points

## Purpose
Applies "Double points" promotion if the customer is a first-time orderer or the merchandise subtotal meets the threshold.

## When to Use
When the customer is a first-time orderer (a = true) or the merchandise subtotal is ≥ CNY 200 (d = true).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `d`: Boolean indicating if the merchandise subtotal is ≥ CNY 200.

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion]
2. If the above skill returns false, check if the merchandise subtotal is ≥ CNY 200 (d = true).
3. If true, apply "Double points" promotion.
4. If false, check if the order includes a store-brand item (e = true).
5. If true, apply "Double points" promotion.
6. If all conditions fail, apply "No promotion".

## Verification
Confirm the promotion is "Double points" when a = true or d = true. Validate that the first-order check takes precedence over other conditions.

## Constraints / Guardrails
- Only applies "Double points" when a = true or d = true.
- Does not override other promotions that might apply to the same order.
- Assumes the check-first-order-for-double-points skill correctly handles its condition.

## Output
"Double points" promotion if the customer is a first-time orderer or the merchandise subtotal meets the threshold; otherwise, "No promotion".
