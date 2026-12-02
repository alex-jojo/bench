---
name: OD-od08-h03
description: |
  Applies "Free shipping" promotion when the merchandise subtotal is at least CNY 200, after checking for "Double points" promotion conditions.
---

# OD-od08-h03: Free Shipping Based on Subtotal

## Purpose
Applies "Free shipping" promotion when the merchandise subtotal meets the threshold, after checking for higher-priority promotions.

## When to Use
- When the merchandise subtotal is ≥ CNY 200 (d)
- Only if no higher-priority promotions (e.g., "Double points") apply

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. [reuse skill: apply-double-points-based-on-conditions when: any of the three conditions (e, b+d, a+c) are met provides: "Double points"]
2. If "Double points" is not applied, check if d (subtotal ≥ CNY 200) is true. If yes, apply "Free shipping".
3. If neither promotion applies, default to "No promotion".

## Verification
- Confirm "Double points" is applied if any of the three conditions (e, b+d, a+c) are met.
- Ensure "Free shipping" is applied only when d is true and no higher-priority promotions apply.
- Default to "No promotion" if none of the conditions are met.

## Constraints / Guardrails
- "Double points" conditions must be checked first before evaluating free shipping.
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if neither promotion applies.

## Output
"Free shipping" if d is true and no higher-priority promotions apply; otherwise "No promotion".
