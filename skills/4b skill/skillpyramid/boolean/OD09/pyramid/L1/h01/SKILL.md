---
name: OD-od09-h01
description: |
  Applies "Double points" promotion when membership status is true and is the first true condition in the evaluation sequence.
---

# OD-od09-h01

## Purpose
Applies "Double points" promotion when membership status is true and is the first true condition in the evaluation sequence.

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
1. [reuse skill: cny-20-off-first-condition | when: a (first order) AND c (app) AND d (subtotal ≥ 200) | provides: "CNY 20 off" promotion]
2. If the above condition is not met, check if e (store-brand) AND f (Saturday) → true (but evaluated after Condition 1).
3. If Condition 2 is true, apply "CNY 20 off".
4. If all conditions are false, default to "No promotion".

## Verification
Confirm the promotion is "CNY 20 off" by checking:
- a = true, c = true, d = true
- This condition is evaluated first in the sequence

## Constraints / Guardrails
- Only applies when a, c, and d are true
- Overrides "No promotion" if conditions are met
- Does not apply if other conditions are evaluated first

## Output
"CNY 20 off" promotion applies when first order (a), app (c), and subtotal ≥ 200 (d) are true. If no conditions are met, default to "No promotion".
