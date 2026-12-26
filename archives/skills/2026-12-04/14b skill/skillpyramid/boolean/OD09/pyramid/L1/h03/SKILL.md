---
name: od-od09-h03
description: |
  Apply promotion rules for first-order app users using shared evaluation logic
---

# Evaluate Promotion for First-Order App Users

## Purpose
Determine the correct promotion for first-time app users by delegating to a standardized promotion evaluation process.

## When to Use
When processing an order that is the customer's first (a) and placed via the app (c), but also needs to consider other potential promotions.

## Inputs / Expected Context
- Boolean values for facts a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: promotion evaluation needed | provides: promotion selection]
2. Use the output of the shared promotion evaluation to determine the applicable promotion for this order

## Verification
Confirm that the promotion selection follows the shared priority sequence: a AND b > d AND e > f AND c > default.

## Constraints / Guardrails
- Must use the shared promotion evaluation logic
- Cannot override the priority sequence defined in the shared skill
- Default is only used when all conditions fail

## Output
The first matching promotion from the shared evaluation sequence: "Double points", "Free shipping", "CNY 20 off", or "No promotion"
