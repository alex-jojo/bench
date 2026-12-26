---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Conditional Item Rules
- **a (Tea):** Required when `first_order` is true.
- **b (Cookies):** Required when `member` is true OR `first_order` is true.
- **c (Birthday card):** Required when `birthday` is true.
- **d (Tasting sample):** Never required under any conditions.
- **e (Decorative ribbon):** Required when `gift_wrap` is true.
- **f (Extra cushioning pad):** Required when `courier` is true.
- **x (Brand sticker):** Required when `member` is true, but excluded when both `member` and `courier` are true.
- **y (Coaster):** Excluded when `first_order` is true AND `courier` is true.

## Procedure

## Procedure

1. Verify order attributes (birthday, member, first_order, gift_wrap, courier) from the order slip.
2. Cross-check required items against the inclusion rules above.
3. Pack items based on validated conditions.
4. Explicitly exclude items with profile-specific exclusions (e.g., x when member and courier are both true, y for first_order courier profiles).
5. Seal the box only when it contains exactly one unit of every required item and no unneeded items.
