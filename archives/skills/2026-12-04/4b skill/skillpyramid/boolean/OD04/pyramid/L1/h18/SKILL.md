---
name: OD-od04-h18
description: |
  Determines promotion based on first order status (a) and delegates to specialized skills for other conditions.
---

# OD-od04-h18

## Purpose
Applies "Double points" promotion when the customer's first order is confirmed, delegating to other skills for remaining conditions.

## When to Use
When the customer's first order status (a) is true, or when other conditions (b, c, d, e, f) are evaluated sequentially.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status
- c: App usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Order placed on weekend

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points" promotion]
2. If a is false, evaluate subsequent conditions (b, c, d, e, f) in order.
3. Apply "CNY 20 off" if any of the remaining conditions are true.
4. Apply "Free shipping" if none of the conditions are met.
5. Default to "No promotion" if all conditions fail.

## Verification
Confirm "Double points" is applied when a is true. Validate that other conditions are evaluated only when a is false. Ensure "No promotion" is used when no conditions are met.

## Constraints / Guardrails
- Only applies "Double points" when a is true; does not evaluate other conditions.
- Delegates to FIRST_ORDER_PROMOTION for a condition check.
- Other conditions (b, c, d, e, f) are evaluated sequentially if a is false.
- "No promotion" is only applied when all conditions fail.

## Output
"Double points" if a is true; otherwise, delegates to other promotion skills for final determination.
