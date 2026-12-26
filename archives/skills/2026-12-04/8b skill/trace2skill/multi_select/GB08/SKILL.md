---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **a (Tea)**: Required when `first_order` or `member` is true.
- **b (Cookies)**: Required when `first_order` or `member` is true.
- **c (Birthday card)**: Required only when `birthday` is true.
- **d (Tasting sample)**: Required when `gift_wrap` is false.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true and `gift_wrap` is false.
- **x (Brand sticker)**: Required when `member` is true.
- **y (Coaster)**: Required only when `first_order` is true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify `birthday`, `gift_wrap`, `member`, `courier`, and `first_order` attributes from the order slip.
2. Pack items based on inclusion rules: include `c` if `birthday` is true, `d` if `gift_wrap` is false, `e` if `gift_wrap` is true, and `f` if `courier` is true and `gift_wrap` is false.
3. Seal the box only after confirming all required items are included (exactly one unit per rule) and no extras are present.
