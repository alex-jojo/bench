---
name: multi-select-gb11-r09
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Reuse
---

# Gift Box Packing Rules Based on Order Attributes with Conditional Reuse

## Purpose
Apply conditional item inclusion rules based on order attributes while reusing shared logic for consistency and clarity.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like `birthday`, `gift_wrap`, `first_order`, `member`, or `courier` are known

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `first_order`, `member`, `courier`
- Shelf item IDs: c (Birthday card), e (Decorative ribbon), x (Brand sticker)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, or `first_order` are true | provides: conditional item inclusion]
2. Seal the box **only** after confirming all required items are included and no extras are present.

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Assumes `conditional-item-inclusion` handles core conditional logic
- Does not include items like `y` (Coaster) which are never required
- Assumes no overlap between attribute conditions unless explicitly stated

## Output
- A box containing only items required by the active order attributes
