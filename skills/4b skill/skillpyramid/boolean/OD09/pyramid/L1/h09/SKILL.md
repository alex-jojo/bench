---
name: OD-od09-h09
description: |
  Applies "Double points" promotion when membership status is true and is the first true condition in the evaluation sequence.
---

# Double Points Membership First Condition

## Purpose
Determines "Double points" promotion when the customer is a member (b = true) and this condition is the first true in the evaluation sequence.

## When to Use
When evaluating promotions, check if the membership status (b) is true and is the first valid condition in the sequence.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: membership status is true | provides: first true condition check]
2. Apply "Double points" promotion if the reuse skill confirms the condition is met.

## Verification
Confirm the promotion is "Double points" by checking:
- b = true
- The reuse skill validates this condition is evaluated before others in the sequence

## Constraints / Guardrails
- Only applies when b = true
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first

## Output
"Double points" promotion applies when membership status is true and is the first true condition in the sequence.
