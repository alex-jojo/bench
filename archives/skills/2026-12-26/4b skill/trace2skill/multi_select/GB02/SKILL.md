---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **a (Tea)**: Never required under any condition.
- **b (Cookies)**: Required when "gift_wrap" is true.
- **c (Birthday card)**: Required when "birthday" is true.
- **d (Tasting sample)**: Never required.
- **e (Decorative ribbon)**: Required when "courier" is true.
- **f (Extra cushioning pad)**: Required when "courier" is true.
- **x (Brand sticker)**: Required when "courier" and "first_order" are both true.
- **y (Coaster)**: Required when "first_order" is true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check the order attributes (birthday, member, first_order, gift_wrap, courier).
2. Apply inclusion rules to each shelf item based on the attributes.
3. Pack required items using `pack(item)`.
4. Seal the box with `seal()` once all required items are packed.
