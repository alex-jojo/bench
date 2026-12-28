---
name: OD-od01-h09
description: |
  Evaluates order conditions to determine the applicable promotion, delegating to the double-points-first-order-app skill when relevant.
---

# Order Promotion Determination

## Purpose
Determine the applicable promotion based on order conditions, delegating to the double-points-first-order-app skill when the first order is placed via the app.

## When to Use
When evaluating order conditions (a, c, f) in sequence to identify the first true condition that triggers a promotion.

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)
- f: Order placed on Saturday/Sunday (true/false)
- d: Subtotal ≥ 200 (true/false)
- e: Store-brand item (true/false)
- b: Membership status (true/false)

## Workflow
1. Check if the order is a first order (a) and placed via the app (c).
   [reuse skill: double-points-first-order-app when: a and c are true provides: Double points promotion]
2. If the above condition is true, apply "Double points" promotion.
3. If not, check if the order was placed on Saturday or Sunday (f). If true, apply "Free shipping" promotion.
4. If neither a/c nor f is true, check if the subtotal (d) is ≥ 200. If true, apply "CNY 20 off" promotion.
5. If none of the above conditions are met, apply "No promotion".

## Verification
Confirm the promotion by checking the order's a, c, f, d, e, and b facts in sequence and ensuring the first true condition is correctly applied.

## Constraints / Guardrails
- Only applies the double-points-first-order-app skill when both a and c are true.
- Does not override other promotion rules if they are also applicable.
- Assumes the order context includes all six facts (a, b, c, d, e, f).

## Output
The promotion applied based on the first true condition (a, c, f, or d) or "No promotion" if none are met.
