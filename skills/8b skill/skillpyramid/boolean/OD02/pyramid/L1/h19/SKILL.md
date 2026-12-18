---
name: OD-od02-h19
description: |
  Applies "Double points" promotion using shared condition evaluation logic for first-order app customers with membership.
---

# OD-od02-h19

## Purpose
Applies the "Double points" promotion when the customer's first order through the app with membership status "Member" meets the condition-checking workflow.

## When to Use
When determining promotions for orders that meet the criteria of being a first order, placed via app, and with membership status "Member".

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Reuse of shared condition evaluation logic to determine promotion eligibility.

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: a, b, c | provides: promotion selection]
2. If the first condition (a, b, c) is true, apply "Double points".
3. If the first condition is false, evaluate subsequent conditions using the shared logic.
4. If no conditions are met, default to "No promotion".

## Verification
Confirm promotion selection by checking the condition order and ensuring the first true condition triggers "Double points".

## Constraints / Guardrails
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- Cannot apply "Double points" unless the first condition (a, b, c) is met.
- Avoid assuming "CNY 20 off" applies to a = true scenarios.

## Output
Promotion label: "Double points" if conditions are met, otherwise default to "No promotion".
