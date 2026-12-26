---
name: OD-od02-h15
description: |
  Determines the promotion based on the first true condition in the order's evaluation sequence.
---

# OD-od02-h15: First Order Promotion

## Purpose
Applies "Double points" promotion when the order is a first order (a = true), delegating condition evaluation to a shared promotion logic.

## When to Use
When the order is a first order (a = true) and the promotion logic requires sequential condition evaluation.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment when: a is true provides: promotion]
If the first condition (a = true) is met, the shared promotion logic applies "Double points". If the first true condition is different (e.g., d = true), the shared skill applies "CNY 20 off". If no conditions are true, "No promotion" is applied.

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
