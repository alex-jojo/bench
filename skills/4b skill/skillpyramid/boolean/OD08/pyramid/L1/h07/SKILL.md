---
name: OD-od08-h07
description: |
  Applies "Free shipping" promotion when the order is placed on Saturday, with priority to "Double points" conditions first.
---

# Apply Free Shipping Based on Saturday Placement

## Purpose
Applies "Free shipping" promotion when the order is placed on Saturday, after checking higher-priority "Double points" conditions.

## When to Use
- When the order is placed on Saturday (f)
- As a fallback when no other promotions apply

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. [reuse skill: apply-double-points-based-on-conditions | when: any of the three conditions (e, b+d, a+c) are met | provides: "Double points" promotion]
2. If "Double points" is not applied, check if f (Saturday/Sunday) is true.
3. If f is true, apply "Free shipping".
4. Else, apply "No promotion".

## Verification
- Confirm "Double points" is applied if any of the three conditions are met.
- Ensure "Free shipping" is applied only when no other promotions are valid and the order is on Saturday.
- Validate that all six facts are used across conditions.

## Constraints / Guardrails
- "Double points" conditions must be checked first.
- "Free shipping" is only applied if no other promotions are valid and the order is on Saturday.
- Default to "No promotion" if neither "Double points" nor "Free shipping" applies.

## Output
"Double points" if any of the three conditions are met; otherwise, "Free shipping" if the order is on Saturday; otherwise, "No promotion".
