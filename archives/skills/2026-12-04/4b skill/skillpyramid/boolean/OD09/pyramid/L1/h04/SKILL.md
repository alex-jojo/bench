---
name: OD-od09-h04
description: |
  Evaluates promotion based on membership status and first condition in the sequence.
---

# OD-od09-h04: Membership and First Condition Promotion

## Purpose
Applies "Double points" promotion when the customer is a member (b = true) and this condition is the first true in the evaluation sequence.

## When to Use
When assessing promotions, check if the membership status (b) is true and is the first valid condition in the sequence.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a, c, d are true and evaluated first | provides: "CNY 20 off" promotion]
2. If the reuse skill returns "CNY 20 off", apply the promotion.
3. If not, check if b = true and is first condition. If yes, apply "Double points".
4. If not, evaluate subsequent conditions (e, f) in order.
5. If none apply, use the default.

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
