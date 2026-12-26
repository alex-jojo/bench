---
name: OD-od08-h06
description: |
  Applies "Double points" promotion based on specific order conditions evaluated in sequence.
---

# Apply Double Points Based on Conditions

## Purpose
Applies "Double points" promotion based on specific order conditions evaluated in sequence.

## When to Use
- When any of the three conditions (store-brand item, member+subtotal, first-order+app) are met in order.

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: any of the three conditions (e, b+d, a+c) are met | provides: "Double points" promotion]

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points".
- Ensure all six facts are used across conditions.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c).
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion".
