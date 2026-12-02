---
name: OD-od02-h08
description: |
  Determines the correct promotion label based on order conditions, delegating to a shared condition-evaluation skill.
---

# Order Promotion Determination

## Purpose
Applies the correct promotion label by delegating condition evaluation to a shared skill.

## When to Use
When assessing promotions for an order based on predefined condition checks.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: a, b, c, d, e, f | provides: promotion application]
The skill evaluates conditions in sequence and applies the first true condition's promotion. If all conditions are false, "No promotion" is applied.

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
