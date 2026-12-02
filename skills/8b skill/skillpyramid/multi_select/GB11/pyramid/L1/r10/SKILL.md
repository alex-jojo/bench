---
name: multi-select-gb11-r10
description: |
  Skill: Gift Box Packing Policy for Profile-11 with conditional item inclusion
---

# Gift Box Packing Policy for Profile-11

## Purpose
Apply conditional item inclusion rules for Profile-11, reusing shared logic for attribute-based item selection.

## When to Use
- When packing a gift box for Profile-11 with known order attributes
- When `birthday` and `gift_wrap` attributes are true

## Inputs / Expected Context
- Order attributes: `birthday` (true), `gift_wrap` (true)
- Shelf item IDs: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: `birthday` and `gift_wrap` are true | provides: base item inclusion rules]
2. **Exclude** items `x` (Brand sticker) and `y` (Coaster) from the final box
3. **Seal** the box when it contains exactly the required items (no extras, no omissions)

## Verification
- Confirm items `b`, `d`, `a`, `e`, and `c` are included when `birthday` and `gift_wrap` are true
- Ensure `x` and `y` are explicitly excluded

## Constraints / Guardrails
- Only applies to Profile-11 with `birthday` and `gift_wrap` true
- Does not handle untested conditions like `courier`, `member`, or `first_order`
- Assumes no overlap between attribute conditions unless explicitly stated

## Output
- A box containing only items required by `birthday` and `gift_wrap` attributes, excluding `x` and `y`
