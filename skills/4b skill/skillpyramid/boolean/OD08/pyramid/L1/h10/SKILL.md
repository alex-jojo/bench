---
name: OD-od08-h10
description: |
  Applies "Double points" promotion based on ordered conditions, delegating to shared logic.
---

# OD-od08-h10

## Purpose
Applies "Double points" promotion by delegating to the shared condition evaluation logic.

## When to Use
- When the customer is a Member (b) and places an order through the app (c), triggering the "Double points" promotion via shared conditions.

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: b and c | provides: "Double points" promotion]

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points".
- Ensure all six facts are used across conditions.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c).
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion".
