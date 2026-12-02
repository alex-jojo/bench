---
name: OD-od09-h11
description: |
  Applies "Double points" promotion when membership status is true and is the first valid condition in the sequence, with reuse of CNY 20 off first condition logic
---

# OD-od09-h11

## Purpose
Delegates promotion decision to the "CNY 20 off first condition" skill when membership status (b) is true and is the first valid condition in the sequence.

## When to Use
When evaluating promotions, check if the membership status (b) is true and is the first valid condition in the sequence, while also checking the CNY 20 off first condition logic.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a = true, c = true, d = true | provides: CNY 20 off promotion]
2. If the above condition is met, apply "CNY 20 off" promotion
3. If not, check if membership status (b) is true and is the first valid condition in the sequence
4. If so, apply "Double points" promotion

## Verification
Confirm the promotion is "CNY 20 off" by checking:
- a = true
- c = true
- d = true
- This condition is evaluated before others in the sequence
Confirm the promotion is "Double points" by checking:
- b = true
- This condition is evaluated before others in the sequence

## Constraints / Guardrails
- Prioritizes "CNY 20 off" promotion if a, c, d are true and evaluated first
- Applies "Double points" promotion only if "CNY 20 off" conditions are not met
- Ensures condition evaluation order follows the specified sequence

## Output
"Double points" promotion applies when membership status is true and is the first valid condition in the sequence, or "CNY 20 off" promotion applies when a, c, d are true and evaluated first.
