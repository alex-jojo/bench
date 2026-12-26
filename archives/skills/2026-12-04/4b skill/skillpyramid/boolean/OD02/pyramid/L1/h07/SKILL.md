---
name: OD-od02-h07
description: |
  Applies promotion based on order conditions using shared logic.
---

# Order Promotion Assignment (First Order Member)

## Purpose
Applies promotion based on order conditions using shared logic.

## When to Use
When determining promotions for first-order members with app usage.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: a AND b | provides: promotion assignment]
Evaluate conditions in sequence: a → b → c → d → e → f
Apply the promotion associated with the first true condition
If no conditions are true, apply "No promotion"

## Verification
- Confirm the order facts match the evaluated conditions
- Validate the promotion aligns with the first true condition's rule
- Ensure condition priority is respected

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Promotion rules must be explicitly defined for each condition
- "No promotion" applies only when all conditions are false

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
