---
name: OD-od08-h02
description: |
  Applies promotions based on order conditions using a shared double points logic.
---

# Apply Promotions Based on Order Conditions

## Purpose
Applies promotions based on order conditions using a shared double points logic.

## When to Use
- When an order meets any of the three conditions (store-brand item, member+subtotal, first-order+app) in order
- When the first true condition is d (subtotal ≥ CNY 200), apply "CNY 20 off"
- When the first true condition is f (Saturday/Sunday), apply "Free shipping"
- Otherwise apply "No promotion"

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: any of the three conditions (e, b+d, a+c) are met in order | provides: "Double points" promotion]
1. Check if e (store-brand item) is true. If yes, apply "Double points".
2. Else, check if b (member) and d (subtotal ≥ 200) are true. If yes, apply "Double points".
3. Else, check if a (first order) and c (app) are true. If yes, apply "Double points".
4. Else, check if f (Saturday/Sunday) is true. If yes, apply "Free shipping".
5. Else, apply "No promotion".

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points".
- Ensure all six facts are used across conditions.
- Verify that "CNY 20 off" is applied when d is the first true condition.
- Confirm "Free shipping" is applied when f is the first true condition.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c → f).
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.
- Ensure the shared skill is used for condition checking.

## Output
"Double points" if any of the three conditions are met; otherwise "CNY 20 off", "Free shipping", or "No promotion".
