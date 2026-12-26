---
name: OD-od08-h20
description: |
  Applies "Double points" promotion based on ordered conditions using a reusable logic module.
---

# OD-od08-h20: Double Points Promotion Logic

## Purpose
Applies "Double points" promotion using a shared logic module that evaluates three ordered conditions.

## When to Use
- When an order meets any of the three conditions in sequence: store-brand item (e), member+subtotal (b+d), first-order+app (a+c)

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: e, b+d, a+c | provides: "Double points" promotion]

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points".
- Ensure all six facts are used across conditions.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c).
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion"
