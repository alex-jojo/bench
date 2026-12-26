---
name: OD-od09-h20
description: |
  Applies "Double points" promotion when membership status (b) is true and this condition is the first valid in the evaluation sequence, leveraging a shared atomic skill for consistency.
---

# OD-od09-h20

## Purpose
Applies "Double points" promotion when membership status (b) is true and this condition is the first true condition in the sequence, delegating logic enforcement to the shared skill for consistency.

## When to Use
When evaluating promotions, prioritize the membership status (b) as the first true condition in the sequence, delegating logic enforcement to the shared skill.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: membership status (b) is true and is the first true condition in the sequence | provides: "CNY 20 off" promotion]
2. Confirm the promotion is "Double points" by checking:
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
