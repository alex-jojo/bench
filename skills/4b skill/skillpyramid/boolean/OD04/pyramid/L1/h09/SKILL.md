---
name: OD-od04-h09
description: |
  Applies "Double points" promotion when the customer is a first-time orderer, leveraging a delegated check skill.
---

# Check First Order for Double Points (Rewritten)

## Purpose
Applies "Double points" promotion when the customer is a first-time orderer, leveraging a delegated check skill.

## When to Use
When evaluating promotions for an order, specifically when checking if the customer is a first-time orderer (a = true).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- Other conditions (b, c, d, e, f) as defined in the promotion logic.

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a is true | provides: check if first order]
2. If the reuse skill confirms `a` is true, apply "Double points" promotion.
3. If `a` is false, evaluate subsequent conditions (b, d, f) in order.
4. If none apply, default to "No promotion".

## Verification
Confirm "Double points" is applied when `a` is true. Validate that the reuse reference correctly delegates the first-order check to the specialized skill.

## Constraints / Guardrails
- Only applies "Double points" when `a` is true; other conditions are handled by separate skills.
- Does not evaluate `b`, `c`, `d`, `e`, or `f` directly; relies on delegated skills for those checks.
- Assumes the check-first-order-for-double-points skill correctly implements its logic.

## Output
"Double points" promotion if the customer is a first-time orderer; otherwise, delegates to other promotion conditions or defaults to "No promotion".
