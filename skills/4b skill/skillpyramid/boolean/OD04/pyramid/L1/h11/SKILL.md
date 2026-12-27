---
name: OD-od04-h11
description: |
  Applies promotions based on order conditions, delegating first-order checks to a reusable skill.
---

# Check First Order for Double Points

## Purpose
Applies promotions based on order conditions, delegating first-order checks to a reusable skill.

## When to Use
When evaluating promotions for an order, particularly when checking if the customer is a first-time orderer (a).

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `b`: Membership status.
- `c`: App usage.
- `d`: Subtotal ≥200.
- `e`: Store-brand item.
- `f`: Order day (Saturday/Sunday).

## Workflow
1. [reuse skill: check-first-order-for-double-points | when: a is true | provides: check if first order] → If true, apply "Double points".
2. If false, check if membership (b) and app use (c) are true for "CNY 20 off".
3. If those fail, check if subtotal ≥200 (d) and store-brand (e) are true for "Free shipping".
4. Else, default to "No promotion".

## Verification
Confirm the promotion is "Double points" when a = true. Validate that no other conditions override this in the store's logic.

## Constraints / Guardrails
- Only applicable when a = true.
- Does not consider other conditions (b, c, d, e, f) as they are handled by separate skills.
- Delegates first-order check to the reusable skill as specified.

## Output
"Double points" promotion if the customer is a first-time orderer; otherwise, applies subsequent conditions or defaults.
