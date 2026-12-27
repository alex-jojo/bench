---
name: OD-od05-h12
description: |
  Applies "Double points" for first-order members via app. Uses reuse reference for weekend free shipping.
---

# OD-od05-h12

## Purpose
Applies "Double points" promotion for first-time orders from members via the app, with reuse of weekend free shipping logic.

## When to Use
When the customer is a first-time order (a = true), a member (b = true), and placed via the app (c = true). If conditions fail, check subsequent rules.

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)
- c: Order placed via app (true/false)
- f: Order day (true for Saturday/Sunday)

## Workflow
1. Check if a, b, and c are all true. If so, apply "Double points" promotion.
2. If not, check if d (subtotal ≥ CNY 200) or e (store-brand item) is true. If so, apply "CNY 20 off".
3. [reuse skill: free-shipping-on-weekend | when: f = true | provides: Free shipping]
4. If none of the above, apply "No promotion".

## Verification
Confirm a, b, c, d, e, and f are evaluated correctly. Validate that "Free shipping" is applied only when f = true.

## Constraints / Guardrails
- "Double points" takes precedence over other promotions.
- "Free shipping" only applies when f = true and other conditions fail.
- Assumes all six facts (a–f) are used exactly once across conditions.

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on conditions.
