---
name: OD-od02-h09
description: |
  Applies "Double points" promotion when app and subtotal conditions are met.
---

# OD-od02-h09: Double Points Promotion

## Purpose
Applies "Double points" promotion when an order is placed via the app and meets the subtotal threshold.

## When to Use
When an order is placed through the app (c) and has a subtotal ≥ CNY 200 (d), and these are the first true conditions in sequence.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Promotion rules defined by condition priority

## Workflow
[reuse skill: condition-based-promotion-assignment | when: a → b → c → d → e → f | provides: first true condition promotion]
The promotion is determined by evaluating conditions in sequence: a → b → c → d → e → f. If the first true condition is c (app) and d (subtotal ≥ 200), "Double points" is applied.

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
