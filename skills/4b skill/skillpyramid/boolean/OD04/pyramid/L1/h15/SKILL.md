---
name: OD-od04-h15
description: |
  Applies "Double points" promotion when the customer's first order (a) is true, using a reuse reference to the FIRST_ORDER_PROMOTION skill.
---

# OD-od04-h15

## Purpose
Applies "Double points" promotion when the customer's first order status (a) is true, delegating logic to the FIRST_ORDER_PROMOTION skill.

## When to Use
When the customer's first order status (a) is true, and no other conditions override this.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- Other facts (b, c, d, e, f) are used in subsequent conditions if this fails.

## Workflow
1. Check if the customer's first order (a) is true.
2. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points" promotion]
3. If a is false, delegate to subsequent conditions for "CNY 20 off" or "Free shipping".

## Verification
Confirm the promotion is "Double points" when a is true. Validate against feedback where "No promotion" was incorrectly submitted.

## Constraints / Guardrails
- Only applies when a is true; does not evaluate other conditions.
- Delegates to other skills for remaining conditions.

## Output
"Double points" if a is true; otherwise, delegates to other promotions.
