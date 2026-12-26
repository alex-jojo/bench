---
name: double-points-for-multiple-conditions
description: |
  Applies "Double points" promotion based on specific order conditions evaluated in sequence.
---

# Double Points for Multiple Conditions

## Purpose
Applies "Double points" promotion based on specific order conditions evaluated in sequence.

## When to Use
- When an order includes a store-brand item (e)
- When the customer is a member (b) and the subtotal is ≥ CNY 200 (d)
- When the order is the first (a) and placed via the app (c)

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: e or (b and d) or (a and c) | provides: "Double points" promotion]

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points".
- Ensure all six facts are used across conditions.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c).
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion".
