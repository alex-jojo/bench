---
name: OD-od09-h07
description: |
  Applies "Double points" promotion when membership status is true and this condition is the first valid in the evaluation sequence, using a reuse reference to CNY 20 off logic.
---

# OD-od09-h07

## Purpose
Applies "Double points" promotion when membership status is true and this condition is first in the evaluation sequence, leveraging a reuse reference to the CNY 20 off logic.

## When to Use
When evaluating promotions, check if the membership status (b) is true and this condition is evaluated first in the sequence.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a = true, c = true, d = true | provides: first true condition check]
2. If the reused skill confirms the condition is first true, apply "Double points" promotion.
3. If not, evaluate subsequent conditions (d and c, then f) in sequence.

## Verification
Confirm "Double points" applies by checking:
- b = true
- The reused skill confirms this condition is first in the evaluation sequence

## Constraints / Guardrails
- Only applies when b = true
- Overrides other promotions if this condition is first
- Does not apply if other conditions are evaluated first

## Output
"Double points" promotion applies when membership status is true and this condition is first in the evaluation sequence.
