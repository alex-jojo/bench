---
name: OD-od04-h13
description: |
  Applies "Double points" promotion when the customer's first order (a) is true, delegating to FIRST_ORDER_PROMOTION for condition prioritization.
---

# OD-od04-h13

## Purpose
Applies "Double points" promotion when the customer's first order status (a) is true, leveraging the FIRST_ORDER_PROMOTION skill for condition prioritization.

## When to Use
When the customer's first order status (a) is true, and no other conditions override this. Delegates to subsequent conditions if a is false.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- Other facts (b, c, d, e, f) are used in subsequent conditions if this fails.

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points"]
2. If the first condition (a) is false, delegate to subsequent conditions for "CNY 20 off" or "Free shipping".

## Verification
Confirm the promotion is "Double points" when a is true. Validate against feedback where "No promotion" was incorrectly submitted.

## Constraints / Guardrails
- Only applies when a is true; does not evaluate other conditions.
- Delegates to other skills for remaining conditions.

## Output
"Double points" if a is true; otherwise, delegates to other promotions.
