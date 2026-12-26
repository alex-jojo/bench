---
name: OD-od02-h16
description: |
  Determines the correct promotion based on order conditions using a shared logic skill.
---

# Order Promotion Determination

## Purpose
Applies the correct promotion based on order conditions using a shared logic skill.

## When to Use
When determining promotions based on order conditions evaluated in sequence.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: order facts | provides: promotion assignment]
1. Delegate promotion logic to the shared condition-based-promotion-assignment skill
2. The skill evaluates conditions in sequence: a → b → c → d → e → f
3. Applies the promotion associated with the first true condition
4. If no conditions are true, applies "No promotion"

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
