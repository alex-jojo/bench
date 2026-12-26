---
name: OD-od08-h08
description: |
  Applies "Double points" promotion based on order conditions evaluated in sequence.
---

# OD-od08-h08

## Purpose
Delegates promotion decision to a shared skill that evaluates conditions in order.

## When to Use
- When order conditions (store-brand item, member+subtotal, first-order+app) are checked in sequence.

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: order conditions | provides: promotion decision]

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points".
- Ensure all six facts are used across conditions.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c).
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion"
