---
name: od-od09-h02
description: |
  Applies "CNY 20 off" promotion for app orders with ≥CNY 200 subtotal using shared condition evaluation
---

# Promotion Decision for App and Subtotal

## Purpose
Applies "CNY 20 off" promotion when conditions c (app) and d (subtotal ≥ CNY 200) are met, leveraging shared condition evaluation logic.

## When to Use
When evaluating promotions for orders placed via the app with a subtotal of at least CNY 200.

## Inputs / Expected Context
- Order placement method (app)
- Subtotal amount (≥ CNY 200)
- Access to shared condition evaluation logic

## Workflow
[reuse skill: condition-evaluation-sequence | when: c AND d | provides: promotion decision]
If conditions c (app) and d (subtotal ≥ CNY 200) are true, apply "CNY 20 off" promotion. This follows the shared condition-checking workflow where c AND d directly activates this promotion.

## Verification
Confirm promotion is "CNY 20 off" when conditions c and d are met. Validate that the shared evaluation sequence correctly identifies this combination.

## Constraints / Guardrails
- Requires proper condition evaluation order
- Only applies to app orders with ≥ CNY 200 subtotal
- Does not override other promotions from higher-priority conditions

## Output
"CNY 20 off" promotion when conditions c and d are satisfied
