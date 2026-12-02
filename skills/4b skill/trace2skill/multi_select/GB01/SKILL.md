---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

Use the following conditions:
- **a (Tea)**: required when first_order is true
- **b (Cookies)**: required when birthday is true or first_order is true
- **c (Birthday card)**: required when birthday is true
- **d (Tasting sample)**: required when birthday is true and courier is true
- **e (Decorative ribbon)**: required when gift_wrap is true
- **f (Extra cushioning pad)**: required when courier is true
- **x (Brand sticker)**: required when member is true
- **y (Coaster)**: required when courier is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, first_order, gift_wrap, courier)
2. Pack items based on the inclusion rules above
3. Seal the box only when it contains exactly one unit of every required item and no others
