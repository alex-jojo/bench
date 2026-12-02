---
name: multi-select-gb11-r02
description: |
  Gift Packing Skill with Conditional Item Inclusion
---

# Gift Packing Skill with Conditional Item Inclusion

## Purpose
Apply conditional item inclusion rules for gift packing based on order attributes, reusing core logic from `conditional-item-inclusion`.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like `gift_wrap`, `courier`, `first_order` are known

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `courier`, `first_order`
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: `gift_wrap`, `courier`, `first_order` | provides: conditional item inclusion]
2. Pack `d` (Tasting sample) if `gift_wrap` is false (to ensure inclusion in non-gift-wrap scenarios)

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Assumes no overlap between attribute conditions unless explicitly stated
- Does not handle untested or conflicting rules (e.g., `a` for `gift_wrap`)

## Output
- A box containing only items required by the active order attributes
