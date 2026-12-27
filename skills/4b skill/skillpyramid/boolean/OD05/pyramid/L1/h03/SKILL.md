---
name: OD-od05-h03
description: |
  Applies promotions based on customer attributes and order details.
---

# OD-od05-h03: Promotion Logic

## Purpose
Applies store promotions based on customer membership, order subtotal, and order day.

## When to Use
When evaluating promotions for an order, check conditions in order of precedence: membership and subtotal, then app usage/weekend, then default.

## Inputs / Expected Context
- a: First order flag
- b: Membership status
- c: App usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Order day (Saturday/Sunday)

## Workflow
1. Check if b (Membership) and d (Subtotal ≥ 200) are true. If so, apply "CNY 20 off".
2. [reuse skill: free-shipping-on-weekend | when: f = true | provides: "Free shipping"] 
3. If none of the conditions are met, default to "No promotion".

## Verification
Confirm that "CNY 20 off" applies when both b and d are true. Verify "Free shipping" is applied when f = true. Ensure default applies when no conditions are met.

## Constraints / Guardrails
- Only applies "CNY 20 off" when both b and d are true.
- "Free shipping" is explicitly tied to weekend orders (f = true).
- Default applies only when no other conditions are satisfied.

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on conditions.
