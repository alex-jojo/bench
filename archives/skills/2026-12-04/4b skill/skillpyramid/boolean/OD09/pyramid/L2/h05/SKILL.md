---
name: OD-od09-h05
description: |
  Determine "Double points" promotion when the customer is a first-order "Member" (a and b true), leveraging the shared logic of membership status being the first true condition.
---

## Purpose
Determine "Double points" promotion when the customer is a first-order "Member" (a and b true), leveraging the shared logic of membership status being the first true condition.

## When to Use
When evaluating promotions, check if the membership status (b) is true and is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a, c, d are true and evaluated first | provides: "CNY 20 off" promotion]
2. [reuse skill: double-points-membership-first-condition | when: b is true and is first condition | provides: "Double points" promotion]
3. Confirm the promotion is "Double points" by checking:
   - b = true
   - This condition is evaluated before others in the sequence

## Verification
Confirm the promotion is "Double points" by checking:
- b = true
- This condition is evaluated before others in the sequence

## Constraints / Guardrails
- Only applies when b = true
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first

## Output
"Double points" promotion applies when membership status is true and is the first true condition in the sequence.
