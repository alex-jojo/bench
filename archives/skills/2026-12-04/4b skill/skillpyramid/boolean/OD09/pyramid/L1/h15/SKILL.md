---
name: OD-od09-h15
description: |
  Determines "Double points" promotion when the customer is a first order (a = true) and this condition is the first valid condition in the evaluation sequence.
---

# First Order Promotion

## Purpose
Determines "Double points" promotion when the customer is a first order (a = true) and this condition is the first valid condition in the evaluation sequence.

## When to Use
When evaluating promotions, check if the first order status (a) is true and is the first valid condition in the sequence.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. Check if the first order status (a) is true.
2. Confirm this condition is the first valid condition in the evaluation sequence (a, b, c, d, e, f).
3. [reuse skill: cny-20-off-first-condition | when: a = true and is first condition | provides: CNY 20 off promotion]

## Verification
Confirm the promotion is "CNY 20 off" by checking:
- a = true
- This condition is evaluated before others in the sequence

## Constraints / Guardrails
- Only applies when a = true
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first

## Output
"CNY 20 off" promotion applies when the customer is a first order (a = true) and this condition is the first valid condition in the sequence.
