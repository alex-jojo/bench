---
name: OD-od08-h14
description: |
  Applies "Free shipping" when the order meets the specific conditions (d and e), after checking other promotions.
---

# Apply Free Shipping Based on Conditions

## Purpose
Applies "Free shipping" promotion when the order meets the specific conditions (d and e), after checking other promotions.

## When to Use
- When the order has a merchandise subtotal of at least CNY 200 (d) **and** includes a store-brand item (e).

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. [reuse skill: apply-double-points-based-on-conditions | when: any of the three conditions (e, b+d, a+c) are met | provides: "Double points" promotion]
2. If "Double points" is applied, skip to output.
3. Else, check if d (subtotal ≥ 200) and e (store-brand item) are both true.
4. If both are true, apply "Free shipping".
5. Else, apply "No promotion".

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) for "Double points".
- Ensure "Free shipping" is applied only when d and e are true and no other promotions apply.

## Constraints / Guardrails
- "Double points" must be checked first before "Free shipping".
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Free shipping" if d and e are true and no other promotions apply; otherwise "No promotion".
