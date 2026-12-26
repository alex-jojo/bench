---
name: OD-od08-h12
description: |
  Applies "Free shipping" when the order is placed on Saturday (fact f), with priority over "Double points" promotion checks.
---

# Apply Free Shipping on Weekend

## Purpose
Applies "Free shipping" promotion when the order is placed on Saturday (fact f), with priority over other promotions.

## When to Use
- When the order is placed on **Saturday (f)**.

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
[reuse skill: apply-double-points-based-on-conditions | when: any of the three conditions (e, b+d, a+c) are met | provides: "Double points" promotion]
1. Check if the shared "Double points" condition is met. If yes, apply "Double points".
2. Else, check if **fact f (Saturday)** is true. If yes, apply "Free shipping".
3. Else, apply "No promotion".

## Verification
- Confirm the first true condition from the three (e, b+d, a+c) for "Double points".
- Ensure "Free shipping" is applied when fact f is true and no other promotion applies.

## Constraints / Guardrails
- "Double points" checks must occur before "Free shipping" evaluation.
- No conflicting promotions apply when multiple conditions are true.
- Default to "No promotion" if none of the conditions are met.

## Output
"Double points" if any of the three conditions are met; otherwise "Free shipping" if fact f is true, else "No promotion".
