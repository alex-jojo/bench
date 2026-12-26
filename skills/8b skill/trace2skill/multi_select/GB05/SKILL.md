---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **a (Tea)**: Required if `gift_wrap` is true
- **b (Cookies)**: Required if `gift_wrap` is true
- **c (Birthday card)**: Required only when `birthday` is true
- **d (Tasting sample)**: Required if `first_order` is true and `gift_wrap` is false
- **e (Decorative ribbon)**: Required for all gift-wrapped orders (`gift_wrap`: true)
- **f (Extra cushioning pad)**: Always included
- **x (Brand sticker)**: Required only if `gift_wrap` is true
- **y (Coaster)**: Required only if `courier` is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify `birthday`, `gift_wrap`, `courier`, `first_order`, and `member` attributes
2. Apply inclusion rules:
   - Include **c** if `birthday` is true
   - Include **e**, **x**, and **f** if `gift_wrap` is true
   - Include **y** if `courier` is true
   - Include **d** if `first_order` is true
3. Pack items in any order
4. Seal only when box contains exactly one unit of each required item and no extras
