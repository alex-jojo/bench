---
name: OD-od05-h19
description: |
  Evaluates promotions based on three conditions in sequence, with delegated weekend shipping check.
---

# Order Promotion Evaluation

## Purpose
Evaluates promotions based on order characteristics, delegating weekend shipping check to a specialized skill.

## When to Use
When assessing promotions for an order based on first-order status, membership, app usage, and order day.

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)
- c: Ordered via app (true/false)
- d: Subtotal ≥ CNY 200 (true/false)
- e: Store-brand item (true/false)
- f: Order day (Saturday/Sunday, true/false)

## Workflow
1. Check if (a AND d) is true. If yes, apply "Double points" promotion.
2. Else, check if (b AND e) is true. If yes, apply "CNY 20 off" promotion.
3. Else, check if (c AND f) is true. If yes, [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping].
4. If none of the above, apply "No promotion" default.

## Verification
Confirm the order meets the criteria for each condition in sequence. Verify "Free shipping" is applied when f = true and (c AND f) is true.

## Constraints / Guardrails
- Only applies "Free shipping" when f = true and (c AND f) is true.
- Delegation to free-shipping-on-weekend does not override other promotions.
- Assumes f is correctly evaluated as true for weekend orders.

## Output
Applies "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on order characteristics.
