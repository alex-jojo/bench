---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Final inclusion rules
- **a (Tea)**: Required when `gift_wrap` is true OR (`first_order` is true AND `gift_wrap` is false).
- **b (Cookies)**: Required when `gift_wrap` is true OR (`member` is true AND `gift_wrap` is false).
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` is true AND `gift_wrap` is false.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **x (Brand sticker)**: Always required.
- **y (Coaster)**: Never included.

*Note: Items not explicitly listed here are not required under standard policy.*

## Procedure

1. Check order attributes: `birthday`, `first_order`, `gift_wrap`, `member`, and `courier`.
2. Include:
   - `a` (Tea) if `gift_wrap` is true OR (`first_order` is true AND `gift_wrap` is false).
   - `b` (Cookies) if `gift_wrap` is true OR (`member` is true AND `gift_wrap` is false).
   - `c` (Birthday card) if `birthday` is true.
   - `d` (Tasting sample) if `first_order` is true AND `gift_wrap` is false.
   - `e` (Decorative ribbon) if `gift_wrap` is true.
   - `f` (Extra cushioning pad) if `courier` is true.
   - Always include `x` (Brand sticker); exclude `y` (Coaster).
3. Pack items in any order, ensuring no extras.
4. Seal only when the box contains exactly the required items and no unneeded items.
