---
name: OD-od08-h09
description: |
  Determines the correct promotion based on order conditions using a reusable logic module.
---

# OD-od08-h09 Promotion Decision

## Purpose
Delegates promotion determination to a reusable logic module that evaluates order conditions in sequence.

## When to Use
- When assessing promotions for orders with specific conditions (store-brand item, member+subtotal, first-order+app)

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: any of the three conditions (e, b+d, a+c) are met in order | provides: "Double points" if conditions are met, otherwise "No promotion"]

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points".
- Ensure all six facts are used across conditions.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c).
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion".
