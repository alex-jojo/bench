---
name: OD-od09-h18
description: |
  Applies "CNY 20 off" promotion when the first order (a), app (c), and subtotal ≥ 200 (d) are true and evaluated first in the sequence, with a check for "Double points" membership condition first
---

# CNY 20 Off Promotion

## Purpose
Applies "CNY 20 off" promotion when the first order (a), app (c), and subtotal ≥ 200 (d) are all true and evaluated first in the condition sequence, with a check for the "Double points" membership condition first.

## When to Use
When evaluating promotions, first check if the "Double points" condition (membership status true and first in sequence) applies. If not, check if a (first order), c (app), and d (subtotal ≥ 200) are all true and evaluated first in the sequence.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a = true, c = true, d = true | provides: first condition evaluation]
2. If "CNY 20 off" condition is met, apply that promotion.
3. Else, check if d (subtotal ≥ CNY 200) and f (Saturday/Sunday) are both true.
4. If both are true, apply "CNY 20 off".
5. Else, evaluate subsequent conditions.

## Verification
Confirm "CNY 20 off" applies by checking:
- a = true
- c = true
- d = true
- This condition is evaluated before others in the sequence
- "Double points" condition not met

## Constraints / Guardrails
- Only applies when a, c, and d are all true
- Overrides other promotions if this condition is first
- Depends on correct evaluation order of conditions

## Output
"CNY 20 off" promotion applies when first order (a), app (c), and subtotal ≥ 200 (d) are true and evaluated first in the sequence.
