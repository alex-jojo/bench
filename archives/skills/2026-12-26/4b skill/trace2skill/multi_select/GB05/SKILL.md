---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

For each shelf item:
- **a (Tea)**: Always required
- **b (Cookies)**: Always required
- **c (Birthday card)**: Required only if 'birthday' is true
- **d (Tasting sample)**: Required if 'gift_wrap' is true
- **e (Decorative ribbon)**: Required if 'gift_wrap' is true
- **f (Extra cushioning pad)**: Required if 'member' is true
- **x (Brand sticker)**: Required if 'member' is true
- **y (Coaster)**: Required if 'courier' is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

Check each item's inclusion conditions based on the order attributes before packing.

Verify that all required items are packed according to the order's 'birthday', 'member', 'first_order', 'gift_wrap', and 'courier' attributes.
