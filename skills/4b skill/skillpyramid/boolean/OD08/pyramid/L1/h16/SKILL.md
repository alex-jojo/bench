---
name: OD-od08-h16
description: |
  Determines promotion based on order conditions, defaulting to "No promotion" when none of the three conditions are met.
---

# OD-od08-h16: Promotion Decision for Default Case

## Purpose
Determine the promotion for orders that fail to meet the "Double points" conditions, defaulting to "No promotion".

## When to Use
- When the order does not meet the "Double points" criteria
- When the three conditions (store-brand item, member+subtotal, first-order+app) are not satisfied in order

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. [reuse skill: apply-double-points-based-on-conditions | when: order conditions | provides: promotion decision]
2. If "Double points" is returned, apply it.
3. Else, check if the order meets the default criteria (not first order, not via app, subtotal < 200, store-brand item, weekday).
4. If all default criteria are met, apply "No promotion".
5. Else, apply "No promotion" as default.

## Verification
- Confirm the "Double points" skill correctly evaluates the three conditions in order.
- Ensure "No promotion" is applied only when none of the conditions are met.

## Constraints / Guardrails
- The "Double points" skill must evaluate conditions in strict order (e → b+d → a+c).
- Default criteria must match the original skill's conditions.
- No conflicting promotions apply when multiple conditions are true.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion".
