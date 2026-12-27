---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

Use the following conditions:

- a (Tea): required if member is true or (first_order is true and courier is true)
- b (Cookies): required if member is true
- c (Birthday card): required if birthday is true
- d (Tasting sample): optional, include only if no other items are required
- e (Decorative ribbon): required if courier is true or gift_wrap is true
- f (Extra cushioning pad): required if courier is true
- x (Brand sticker): required if birthday is true
- y (Coaster): required if any item is packed

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify delivery method (courier/pickup) and occasion (birthday)
2. Apply inclusion rules based on order attributes (birthday, member, first_order, gift_wrap, courier)
3. Pack required items using `pack(item)`
4. Seal only when box contains exactly one unit of every required item and no others.
