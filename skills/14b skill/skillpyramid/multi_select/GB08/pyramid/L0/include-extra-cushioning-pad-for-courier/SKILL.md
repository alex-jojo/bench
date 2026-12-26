---
name: include-extra-cushioning-pad-for-courier
description: |
  Add extra cushioning pad when courier delivery is requested
---

# Include Extra Cushioning Pad for Courier

## Purpose
Add one unit of item f (Extra cushioning pad) to the gift box when the delivery method is courier.

## When to Use
Triggered automatically when the `courier` attribute is true in the order slip.

## Inputs / Expected Context
- The `courier` attribute from the order slip (must be true)
- Access to the shelf item "f" (Extra cushioning pad)

## Workflow
1. Check if `courier: true` in the current order attributes
2. If true, pack one unit of item f (Extra cushioning pad)
3. Do not pack item f if `courier: false`

## Verification
- Confirm that item f is present in the box when `courier: true`
- Confirm that item f is absent when `courier: false`

## Constraints / Guardrails
- Only applicable when `courier: true`
- Does not depend on other attributes like `birthday`, `member`, or `first_order`
- Must be used as a reusable delegate in higher-level packing skills

## Output
Exactly one unit of item f (Extra cushioning pad) added to the box when `courier: true`
