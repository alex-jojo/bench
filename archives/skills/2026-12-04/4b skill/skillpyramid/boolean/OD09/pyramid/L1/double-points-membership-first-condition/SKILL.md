---
name: double-points-membership-first-condition
description: |
  Determines "Double points" promotion when membership status is true and is the first true condition in the evaluation sequence, with fallback to "CNY 20 off" logic
---

# Double Points Membership First Condition

## Purpose
Determines "Double points" promotion when the customer is a member (b = true) and this condition is the first true in the evaluation sequence. Includes a fallback check for "CNY 20 off" logic when applicable.

## When to Use
When evaluating promotions, check if the membership status (b) is true and is the first valid condition in the sequence. Also checks for "CNY 20 off" logic if applicable.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. Check if membership status (b) is true.
2. Confirm this condition is the first true in the evaluation sequence (a, b, c, d, e, f).
3. [reuse skill: cny-20-off-first-condition | when: a, c, d are true and evaluated first | provides: "CNY 20 off" promotion]
4. Apply "Double points" promotion if b is true and is first in the sequence. If "CNY 20 off" logic applies, use that instead.

## Verification
Confirm the promotion is "Double points" by checking:
- b = true
- This condition is evaluated before others in the sequence
- If "CNY 20 off" logic applies, it takes precedence

## Constraints / Guardrails
- Only applies when b = true
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first
- Fallback to "CNY 20 off" logic if a, c, d are true and first

## Output
"Double points" promotion applies when membership status is true and is the first true condition in the sequence. If "CNY 20 off" logic applies, it takes precedence.
