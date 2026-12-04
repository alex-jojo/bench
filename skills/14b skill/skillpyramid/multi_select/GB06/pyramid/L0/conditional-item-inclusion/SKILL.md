---
name: conditional-item-inclusion
description: |
  Atomic rule for item inclusion based on order attributes
---

# Conditional Item Inclusion Logic

## Purpose
Determine which items to include in the gift box based on order attributes like `birthday`, `gift_wrap`, `first_order`, and `courier`.

## When to Use
Before packing any items, when evaluating which items are required based on the current order's attributes.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. **Birthday Card (`c`)**: Include if `birthday` is true.
2. **Decorative Ribbon (`e`)**: Include if `gift_wrap` is true.
3. **Tea (`a`) and Cookies (`b`)**: Include if `first_order` is true.
4. **Extra Cushioning Pad (`f`)**: Include if `courier` is true.
5. **Tasting Sample (`d`)**: Tentatively include if `courier` is true (requires further validation).
6. **Brand Sticker (`x`)**: No clear rule; exclude unless `member` is true (unconfirmed).
7. **Coaster (`y`)**: No clear rule; exclude unless `first_order` is true (unconfirmed).

## Verification
- Confirm that items are included only when their corresponding attribute is true.
- Ensure no items are included without explicit attribute-based rules.

## Constraints / Guardrails
- This skill does not handle item exclusion rules or complex attribute combinations.
- Items like `d`, `x`, and `y` require additional validation for inclusion.
- This is a foundational rule; higher-level skills may override or extend these conditions.

## Output
A list of item IDs to be packed based on the evaluated order attributes.
