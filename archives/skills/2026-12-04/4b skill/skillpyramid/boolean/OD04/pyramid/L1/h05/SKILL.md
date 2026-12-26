---
name: OD-od04-h05
description: |
  Determines the promotion based on order conditions, delegating to FIRST_ORDER_PROMOTION when the first order status is false.
---

# Order Promotion Determination

## Purpose
Applies the appropriate promotion based on order conditions, delegating to FIRST_ORDER_PROMOTION when the first order status is false.

## When to Use
When evaluating promotions for an order, and the first order status (a) is false, delegate to FIRST_ORDER_PROMOTION to check remaining conditions.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status
- c: Order placed via app
- d: Subtotal over 200 CNY
- e: Store-brand item included
- f: Order placed on Saturday/Sunday

## Workflow
1. Check if the customer's first order (a) is true.
2. If true, apply "Double points" promotion.
3. If false, [reuse skill: FIRST_ORDER_PROMOTION | when: a is false | provides: Remaining promotion logic].
4. If FIRST_ORDER_PROMOTION returns no promotion, apply "No promotion" as default.

## Verification
Confirm the promotion is "No promotion" when all conditions are false. Validate against feedback where "No promotion" was incorrectly submitted.

## Constraints / Guardrails
- Only applies when a is false; does not evaluate other conditions independently.
- Delegates to FIRST_ORDER_PROMOTION for remaining conditions.

## Output
"Double points" if a is true; otherwise, result from FIRST_ORDER_PROMOTION or "No promotion" if none apply.
