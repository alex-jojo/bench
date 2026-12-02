---
name: OD-od09-h13 (Rewritten)
description: |
  Applies "CNY 20 off" promotion when the customer is a member (b) and the order includes a store-brand item (e), with a check for the "CNY 20 off first condition" promotion first.
---

## Purpose
Applies "CNY 20 off" promotion when the "CNY 20 off first condition" (a, c, d) is met, or when the customer is a member (b) and the order includes a store-brand item (e), with the "CNY 20 off first condition" checked first.

## When to Use
When evaluating promotions, first check if the "CNY 20 off first condition" (a, c, d) is met. If not, check if the customer is a member (b) and the order includes a store-brand item (e).

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App order
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend order

## Workflow
1. [reuse skill: cny-20-off-first-condition | when: a = true, c = true, d = true | provides: "CNY 20 off" promotion]
2. If the above reuse fails, check if b = true and e = true.
3. Apply "CNY 20 off" promotion if both conditions are met.
4. If none apply, default to "No promotion".

## Verification
Confirm the promotion is "CNY 20 off" by checking:
- a = true, c = true, d = true (for the first condition)
- Or b = true and e = true (if first condition fails)
- "CNY 20 off first condition" check takes precedence

## Constraints / Guardrails
- "CNY 20 off first condition" check takes precedence
- Only applies if "CNY 20 off first condition" fails
- Overrides other promotions if applicable

## Output
"CNY 20 off" promotion applies when a = true, c = true, d = true, or when b = true and e = true (provided the "CNY 20 off first condition" is not met).
