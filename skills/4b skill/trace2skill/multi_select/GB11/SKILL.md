---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

Use the following conditions to determine item inclusion:

- **a (Tea)**: Required if `gift_wrap` is true or `courier` is true
- **b (Cookies)**: Required if `gift_wrap` is true or `courier` is true
- **c (Birthday card)**: Required if `birthday` is true
- **d (Tasting sample)**: Required if `courier` is true
- **e (Decorative ribbon)**: Required if `gift_wrap` is true
- **f (Extra cushioning pad)**: Required if `courier` is true
- **x (Brand sticker)**: Required if `member` is true
- **y (Coaster)**: Required if `courier` is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (`birthday`, `gift_wrap`, `courier`, `member`, `first_order`)
2. Pack items based on their inclusion rules
3. Seal only when box contains exactly one unit of each required item
