---
name: OD-od08-h13
description: |
  Applies promotion based on order conditions using a reusable double points logic.
---

# OD-od08-h13: Order Promotion Logic

## Purpose
Applies promotion based on order conditions by delegating to a reusable double points logic.

## When to Use
- When evaluating order conditions for promotion eligibility

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: order conditions | provides: promotion application]
```

```text
name: apply-double-points-based-on-conditions
description: Applies "Double points" promotion when any of the three conditions (store-brand item, member+subtotal, first-order+app) are met in order.

# Apply Double Points Based on Conditions

## Purpose
Applies "Double points" promotion based on specific order conditions evaluated in sequence.

## When to Use
- When an order includes a store-brand item (e)
- When the customer is a member (b) and the subtotal is ≥ CNY 200 (d)
- When the order is the first (a) and placed via the app (c)

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. Check if e (store-brand item) is true. If yes, apply "Double points".
2. Else, check if b (member) and d (subtotal ≥ 200) are true. If yes, apply "Double points".
3. Else, check if a (first order) and c (app) are true. If yes, apply "Double points".
4. Else, apply "No promotion".

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points".
- Ensure all six facts are used across conditions.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c).
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion"
