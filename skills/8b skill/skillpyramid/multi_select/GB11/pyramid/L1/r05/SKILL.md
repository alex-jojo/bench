---
name: multi-select-gb11-r05
description: |
  Skill for gift box packing with conditional item inclusion based on order attributes
---

# Gift Box Packing with Conditional Item Inclusion

## Purpose
Apply conditional item inclusion rules to pack a gift box based on order attributes, reusing core logic from `conditional-item-inclusion`.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like `gift_wrap`, `courier`, `birthday`, `member`, or `first_order` are known

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `courier`, `birthday`, `member`, `first_order`
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: conditional item inclusion]
2. Seal the box once all required items are packed.

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Assumes `y` (Coaster) is never required when `gift_wrap` is false
- Does not handle untested or conflicting rules (e.g., `a` for `gift_wrap`)
- Relies on `conditional-item-inclusion` for core logic

## Output
- A box containing only items required by the active order attributes
