---
name: OD-od02-h18
description: |
  Applies promotion based on first true condition using shared logic. If condition a (first order) is true, the promotion is "Double points".
---

# OD-od02-h18: First Order Promotion

## Purpose
Applies "Double points" promotion when the customer is a first-order customer (a = true), leveraging shared condition-evaluation logic.

## When to Use
When determining promotions for first-order customers, prioritizing condition a over other conditions.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: order conditions evaluated in sequence | provides: first true condition's promotion]
If condition a (first order) is true, the promotion is "Double points". Other conditions are irrelevant if a is true.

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
