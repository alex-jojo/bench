---
name: OD-od11-h10
description: |
  Applies the "No promotion" default when none of the three promotion conditions are met, and delegates to the "CNY 20 off" promotion when applicable.
---

# OD-od11-h10: No Promotion Default

## Purpose
Applies the "No promotion" default when none of the three promotion conditions are met, and delegates to the "CNY 20 off" promotion when applicable.

## When to Use
- When none of the three promotion conditions are met
- When the "CNY 20 off" promotion conditions (d and e) are satisfied

## Inputs / Expected Context
- a: First-time customer
- b: Membership status
- c: Order placed via app
- d: Subtotal ≥ CNY 200
- e: Store-brand item included
- f: Order placed on weekend

## Workflow
1. Check if any promotion condition is met:
   - [reuse skill: cny-20-off-store-brand | when: d and e | provides: "CNY 20 off" promotion]
   - Check other conditions (e.g., "Double points" for members, "Free shipping" for weekends)
2. If no promotion applies, apply "No promotion" default.

## Verification
- Confirm no promotion conditions are met
- Verify "CNY 20 off" is applied when d and e are true

## Constraints / Guardrails
- Only applies when no other promotion conditions are met
- Delegates to "CNY 20 off" when d and e are true
- Does not override higher-priority promotions

## Output
"No promotion" applied when no conditions are met, or "CNY 20 off" when d and e are true
