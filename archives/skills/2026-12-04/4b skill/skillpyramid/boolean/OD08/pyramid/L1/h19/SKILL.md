---
name: OD-od08-h19
description: |
  Applies "Free shipping" when both d (subtotal ≥ CNY 200) and e (store-brand item) are true, with delegation to the "Double points" promotion logic for overlapping conditions.
---

# OD-od08-h19: Free Shipping Condition

## Purpose
Applies "Free shipping" when both d (subtotal ≥ CNY 200) and e (store-brand item) are true, while delegating to the "Double points" promotion logic for overlapping conditions.

## When to Use
- When d (subtotal ≥ CNY 200) and e (store-brand item) are both true
- When overlapping conditions with "Double points" promotion are met

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. Check if e (store-brand item) is true. If yes, apply "Double points" via [reuse skill: apply-double-points-based-on-conditions | when: store-brand item | provides: double points logic].
2. Else, check if b (member) and d (subtotal ≥ 200) are true. If yes, apply "Double points" via [reuse skill: apply-double-points-based-on-conditions | when: member+subtotal | provides: double points logic].
3. Else, check if a (first order) and c (app) are true. If yes, apply "Double points" via [reuse skill: apply-double-points-based-on-conditions | when: first-order+app | provides: double points logic].
4. Else, apply "Free shipping".

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) and apply "Double points" via the shared logic.
- Ensure "Free shipping" is applied only when none of the "Double points" conditions are met.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (e → b+d → a+c).
- "Free shipping" takes precedence over "Double points" when both conditions are met.
- Default to "Free shipping" if none of the "Double points" conditions are met.

## Output
"Free shipping" if d and e are true; otherwise, "Double points" if any of the three conditions are met.
