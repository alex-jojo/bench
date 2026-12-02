---
name: pack-f-if-courier
description: |
  Pack item `f` (Extra cushioning pad) when `courier` is true
---

# Pack Extra Cushioning Pad for Courier Delivery

## Purpose
Add the extra cushioning pad to the gift box when the order requires courier delivery.

## When to Use
- `courier` attribute is true (delivery via courier service)

## Inputs / Expected Context
- Order slip with `courier` marked Yes
- Shelf item `f` (Extra cushioning pad) available

## Workflow
1. Check if `courier` is true
2. If true, call `pack("f")` to add one unit of extra cushioning pad
3. Proceed to seal the box after all required items are packed

## Verification
- Confirm `f` is present in the box exactly once when `courier` is true
- Ensure no extra units of `f` are added unless explicitly required

## Constraints / Guardrails
- Only applicable when `courier` is true
- Does not override other packing rules for `f`
- Must be used in conjunction with other item-specific rules

## Output
- Updated box containing `f` if `courier` is true

[reuse skill: pack-f-if-courier | when: courier is true | provides: conditional packing of f]
