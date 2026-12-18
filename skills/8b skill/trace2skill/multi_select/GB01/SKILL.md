---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Mandatory Items
- **b (Cookies)**: Always included.

### Conditional Items
- **a (Tea)**: Required when `gift_wrap` or `first_order` is true.
- **c (Birthday card)**: Required if `birthday` is true (regardless of other attributes).
- **d (Tasting sample)**: Required only if `first_order` is true.
- **e (Decorative ribbon)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, and **y (Coaster)**: Required only if `gift_wrap` is true. Additionally, **f** is required for courier deliveries (`courier` = true).

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check `gift_wrap` status first: add **e**, **x**, and **y** if true. If `courier` is true, also add **f**.
2. Verify `first_order` status: add **a** and **b** if true.
3. Include **c** for birthday occasions (`birthday` = true).
4. Seal only when the box contains exactly the required items and no extras.
