---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Required items by order attribute
- **a (Tea)**: Required when `first_order` is true or `gift_wrap` is true.
- **b (Cookies)**: Required when `gift_wrap` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Required only if `gift_wrap` is true.
- **y (Coaster)**: Never required.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify `birthday`, `gift_wrap`, `first_order`, and `courier` attributes from the order.
2. Pack:
   - a (Tea) and b (Cookies) if `first_order` is true.
   - c (Birthday card) if `birthday` is true.
   - e (Decorative ribbon) and f (Extra cushioning pad) if `gift_wrap` is true.
   - x (Brand sticker) only if `gift_wrap` is true.
3. Seal the box only after confirming it contains exactly one unit of every required item and no extras.
