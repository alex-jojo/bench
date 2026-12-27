---
name: OD-od05-h16
description: |
  Determines the promotion based on first order status and weekend placement, with reuse of free shipping logic.
---

# OD-od05-h16

## Purpose
Applies "Double points" for first orders and delegates weekend promotions to a reusable skill.

## When to Use
When the customer's first order (a) is true, or when the order is placed on a weekend (f = true).

## Inputs / Expected Context
- a: Customer's first order (true/false)
- b: Membership status (Member/Regular)
- f: Order placed on Saturday or Sunday (true/false)

## Workflow
1. Check if the customer's first order (a) is true.
   - If true, apply "Double points" promotion.
2. If a is false, check if the customer is a Member (b = true).
   - If true, apply the promotion for Members (not specified in this skill).
3. If a and b are false, check if the order is placed on a weekend (f = true).
   - If true, [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping].
   - If false, apply the default "No promotion".

## Verification
Confirm the order's first order status (a) and weekend placement (f) to ensure correct promotion application.

## Constraints / Guardrails
- Only applies "Double points" when a is true.
- Uses free-shipping-on-weekend skill for weekend promotions, ensuring no conflicts.
- Assumes f is correctly evaluated as true for weekend orders.

## Output
"Double points" for first orders, "Free shipping" for weekend orders, or "No promotion" otherwise.
