---
name: OD-od02-h10
description: |
  Applies "CNY 20 off" promotion when order subtotal meets condition d.
---

# OD-od02-h10: CNY 20 off Promotion

## Purpose
Applies "CNY 20 off" promotion when the order's merchandise subtotal meets the specified condition.

## When to Use
When evaluating order conditions to determine the appropriate promotion, particularly when the subtotal meets the threshold.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: evaluating order conditions | provides: apply first true condition's promotion]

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
