---
name: OD-od02-h19
description: |
  Determines promotion based on first true condition using shared logic
---

# First Order Promotion Assignment

## Purpose
Applies "Double points" promotion when the customer is a first order (a = true) by delegating to condition evaluation logic.

## When to Use
When the customer's order meets the first condition (a = true) for promotion assignment.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)
- Condition-based-promotion-assignment skill for sequential evaluation

## Workflow
[reuse skill: condition-based-promotion-assignment | when: a = true | provides: promotion assignment]
The promotion is determined by evaluating conditions in sequence. Since a = true, the first condition is met and "Double points" is applied.

## Verification
- Confirm the order facts match the evaluated conditions
- Validate the promotion aligns with the first true condition's rule
- Ensure condition priority is respected through the shared skill

## Constraints / Guardrails
- Delegates to condition-based-promotion-assignment for condition evaluation
- "Double points" applies only when a = true and no higher-priority conditions are met
- Maintains condition evaluation order from the shared skill

## Output
The promotion applied based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
