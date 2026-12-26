---
name: multi-select-gb05-r01
description: |
  Gift Box Packing Rules for Profile-14 with Attribute Mapping
---

## Purpose
Define packing rules for Profile-14 by reusing attribute-driven item inclusion logic while enforcing specific constraints.

## When to Use
When packing a gift box for Profile-14, where `gift_wrap` and `first_order` attributes determine item inclusion.

## Inputs / Expected Context
- Order attributes: `gift_wrap`, `first_order`, `birthday`, `member`, `courier`
- Shelf item IDs: `a`, `b`, `c`, `d`, `e`, `f`, `x`, `y`

## Workflow
1. [reuse skill: attribute-to-item-mapping | when: `gift_wrap`, `first_order`, `birthday`, `courier`, `member` | provides: conditional item inclusion]
2. **Explicit exclusion**: Do not pack `y` (Coaster) under any condition for Profile-14, as it was included but not rewarded in R01 (`gift_wrap` = true, `first_order` = true).
3. Seal only when the box contains exactly the required items (no extras, no omissions).

## Verification
- Confirm items are packed exactly when their corresponding attributes are true.
- Ensure `y` is never included in the final box for Profile-14.

## Constraints / Guardrails
- `y` is explicitly excluded for all conditions in Profile-14.
- `f` (Extra cushioning pad) is never required for Profile-14.
- `x` (Brand sticker) is never required for Profile-14.

## Output
A list of items packed based on evaluated attributes, with no extras or omissions, and `y` excluded entirely.
