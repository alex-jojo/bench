---
name: OD-od09-h17
description: |
  Applies "Double points" promotion when the customer is a member (b = true) and the membership condition is evaluated first in the sequence.
---

## Purpose
Applies "Double points" promotion when the customer is a member (b = true) and the membership condition is evaluated first in the sequence.

## When to Use
When evaluating promotions, check if the membership status (b) is true and is the first valid condition in the evaluation sequence.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a = true, c = true, d = true, and this condition is evaluated first | provides: CNY 20 off promotion]
2. If the above condition is met, apply "CNY 20 off" promotion.
3. Otherwise, apply "Double points" promotion based on membership status (b = true).

## Verification
Confirm the promotion is "Double points" by checking:
- b = true
- The membership condition is evaluated before others in the sequence

## Constraints / Guardrails
- Only applies when b = true
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first

## Output
"Double points" promotion applies when membership status is true and is the first true condition in the sequence.
