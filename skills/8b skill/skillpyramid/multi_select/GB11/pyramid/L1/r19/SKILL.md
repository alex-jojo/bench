---
name: multi-select-gb11-r19
description: |
  Skill: Gift Packing Rules for Profile-14 with Conditional Item Inclusion
---

# Gift Packing Rules for Profile-14 with Conditional Item Inclusion

## Purpose
Apply conditional item inclusion logic to pack items based on order attributes for Profile-14.

## When to Use
- When packing a gift box for a customer with `first_order`: true, `gift_wrap`: true, `birthday`: false, `member`: true, `courier`: false
- When items b, e, a, and d need conditional inclusion based on `first_order` and `gift_wrap`

## Inputs / Expected Context
- Order attributes: `first_order`, `gift_wrap`, `birthday`, `member`, `courier`
- Shelf item IDs: b (Cookies), e (Decorative ribbon), a (Tea), d (Tasting sample)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack item b]
2. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item e]
3. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack item a]
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack item d]
5. Confirm the box contains exactly items b, e, a, and d. Do not include item y (Coaster) under these conditions.
6. Seal only after verifying the correct composition.

## Verification
- Confirm items b, e, a, and d are packed exactly once when their respective attributes are true.
- Ensure no extraneous items (like y) are included in the final box.

## Constraints / Guardrails
- Only applies to the observed profile (`birthday`: false, `member`: true, `first_order`: true, `gift_wrap`: true, `courier`: false).
- Does not handle items x (Brand sticker), f (Extra cushioning pad), or c (Birthday card) under current conditions.
- Must be used with the `conditional-item-inclusion` skill for attribute-based inclusion logic.

## Output
- A gift box containing exactly one unit of items b, e, a, and d when their conditions are met.
- No inclusion of item y (Coaster) under the observed profile's conditions.
