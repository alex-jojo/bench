---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

### Specific Inclusion Conditions
- **a (Tea)**: Required when `first_order` is true AND `member` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` is true AND `member` is true. Not required when `gift_wrap` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true AND `gift_wrap` is true.
- **x (Brand sticker)**: Required when `first_order` is true. Excluded when `member` is true.
- **y (Coaster)**: Never required.

## Procedure

## Procedure
1. Read the order slip to determine attributes (birthday, member, first_order, gift_wrap, courier).
2. Cross-reference attributes with item inclusion rules above.
3. Validate each item against the rules: include only items explicitly required, exclude items explicitly excluded.
4. Pack each required item exactly once (duplicate packing is allowed but unnecessary).
5. Seal the box only when all required items are included and no unneeded items are present.
