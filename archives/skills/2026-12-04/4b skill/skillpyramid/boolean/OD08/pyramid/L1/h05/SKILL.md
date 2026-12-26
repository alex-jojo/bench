---
name: OD-od08-h05
description: |
  Applies "CNY 20 off" promotion when the order was placed via the app (c) is true, with reuse of the double points logic for condition evaluation.
---

# OD-od08-h05

## Purpose
Applies "CNY 20 off" promotion when the order was placed via the app, with delegation to the double points logic for condition evaluation.

## When to Use
- When the order was placed via the app (c) is true.

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. [reuse skill: apply-double-points-based-on-conditions | when: any of the three conditions (e, b+d, a+c) are met in order | provides: "Double points" promotion]
2. If the reused skill returns "Double points", apply it.
3. Else, check if c (app) is true. If yes, apply "CNY 20 off".
4. Else, apply "No promotion".

## Verification
- Confirm the reused skill's conditions are evaluated first.
- If "Double points" is not applied, verify c is true for "CNY 20 off".
- Ensure all six facts are used across conditions.

## Constraints / Guardrails
- Reuse reference must evaluate the three conditions (e, b+d, a+c) in order.
- "CNY 20 off" applies only if "Double points" is not triggered and c is true.
- Default to "No promotion" if neither condition is met.

## Output
"CNY 20 off" if app condition is true and "Double points" is not applied; otherwise "No promotion".
