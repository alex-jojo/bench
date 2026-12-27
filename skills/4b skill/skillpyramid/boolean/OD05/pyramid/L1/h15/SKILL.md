---
name: OD-od05-h15
description: |
  Determines the correct promotion based on order conditions, incorporating a reuse reference for weekend free shipping.
---

# OD-od05-h15

## Purpose
Applies the correct promotion based on order conditions, leveraging a reusable weekend free shipping check.

## When to Use
When evaluating order conditions (a, b, c, d, e, f) to determine the applicable promotion.

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)
- c: Order placed via app (true/false)
- d: Subtotal ≥ 200 (true/false)
- e: Store-brand item (true/false)
- f: Order placed on weekend (true/false)

## Workflow
1. Check if a (first order) AND b (member) AND c (app) are true. If yes, apply [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping].
2. Else, check if d (subtotal ≥ 200) AND f (weekend) are true. If yes, apply [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping].
3. Else, check remaining conditions and apply appropriate promotion.

## Verification
Confirm the order conditions (a, b, c, d, e, f) are correctly evaluated to ensure the right promotion is applied.

## Constraints / Guardrails
- Only applies free shipping when f = true (weekend).
- Assumes all conditions are correctly evaluated as per the task rules.
- Does not conflict with other promotions when applicable.

## Output
Applies "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on first true condition.
