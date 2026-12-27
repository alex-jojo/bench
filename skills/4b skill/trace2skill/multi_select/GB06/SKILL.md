---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **a (Tea)**: Always required
- **b (Cookies)**: Always required
- **c (Birthday card)**: Required when `birthday` is true
- **d (Tasting sample)**: Always required
- **e (Decorative ribbon)**: Required when `gift_wrap` is true
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true
- **x (Brand sticker)**: Required when `courier` is true
- **y (Coaster)**: Required when `courier` is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (`birthday`, `member`, `first_order`, `courier`, `gift_wrap`).
2. Pack items according to the inclusion rules above.
3. Seal only when all required items are packed exactly once.
4. Do not add extra items unless explicitly required by attributes.
