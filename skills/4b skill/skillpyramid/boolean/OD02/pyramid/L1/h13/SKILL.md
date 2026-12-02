---
name: OD-od02-h13
description: |
  Applies "Double points" promotion when a customer is a first-order user and placed via the app, using condition-based logic.
---

# OD-od02-h13: Double Points Promotion for First-Order App Users

## Purpose
Applies "Double points" promotion when a customer is a first-order user and placed via the app, leveraging condition-based evaluation.

## When to Use
When determining promotions for first-order customers who placed orders through the app.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: a (first order) and c (app) | provides: evaluate first condition for promotion]
If the first condition (a and c) is true, apply "Double points" promotion. Otherwise, proceed to next conditions.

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
