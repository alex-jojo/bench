---
name: cny-20-off-first-condition
description: |
  Applies "CNY 20 off" promotion when first order (a), app (c), and subtotal ≥ 200 (d) are true and evaluated first in the sequence
---

# CNY 20 Off First Condition

## Purpose
Determines "CNY 20 off" promotion when the first order status, app usage, and subtotal threshold are all true and evaluated first in the condition sequence.

## When to Use
When evaluating promotions, check if the first order (a), app (c), and subtotal ≥ 200 (d) conditions are all true and evaluated before other conditions.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. Check if a (first order) is true
2. Check if c (app) is true
3. Check if d (subtotal ≥ 200) is true
4. If all three conditions are true and evaluated first in the sequence, apply "CNY 20 off" promotion

## Verification
Confirm the promotion is "CNY 20 off" by checking:
- a = true
- c = true
- d = true
- This condition is evaluated before others in the sequence

## Constraints / Guardrails
- Only applies when a, c, and d are all true
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first

## Output
"CNY 20 off" promotion applies when first order (a), app (c), and subtotal ≥ 200 (d) are true and evaluated first in the sequence.
