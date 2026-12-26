---
name: OD-od04-h12
description: |
  Applies "Double points" promotion based on first-order status and membership.
---

# OD-od04-h12

## Purpose
Applies "Double points" promotion when the customer's first order status (a) is true.

## When to Use
When the customer's first order (a) is true, and no other conditions override this.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status (true/false)
- c: App usage (true/false)
- d: Subtotal (≥CNY 200)
- e: Store-brand item (true/false)
- f: Weekend (Saturday/Sunday)

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points"]
2. If the first condition fails, delegate to subsequent conditions for "CNY 20 off" or "Free shipping".

## Verification
Confirm the promotion is "Double points" when a is true. Validate against feedback where "No promotion" was incorrectly submitted.

## Constraints / Guardrails
- Only applies when a is true; does not evaluate other conditions.
- Delegates to other skills for remaining conditions.

## Output
"Double points" if a is true; otherwise, delegates to other promotions.
