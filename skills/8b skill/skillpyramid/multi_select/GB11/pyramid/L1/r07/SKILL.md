---
name: multi-select-gb11-r07
description: |
  Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion and Coaster Exclusion
---

# Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion

## Purpose
Apply conditional item inclusion rules for gift box packing while explicitly excluding coasters by default.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like `gift_wrap`, `courier`, `birthday`, `member`, or `first_order` are known

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `courier`, `birthday`, `member`, `first_order`
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: any applicable attributes | provides: items based on conditions]
2. Exclude y (Coaster) by default from the final box

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items are packed
- Verify coaster (y) is explicitly excluded

## Constraints / Guardrails
- Does not handle untested or conflicting rules (e.g., `a` for `gift_wrap`)
- Explicitly excludes item y (Coaster) by default
- Assumes no overlap between attribute conditions unless explicitly stated

## Output
- A box containing only items required by the active order attributes, excluding coasters
