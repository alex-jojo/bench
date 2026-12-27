---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a (Tea): required when first_order is true, member and courier are true, or birthday is true
b (Cookies): never required
c (Birthday card): required when birthday is true
d (Tasting sample): never required
e (Decorative ribbon): required when gift_wrap is true
f (Extra cushioning pad): required when courier is true and gift_wrap is true
x (Brand sticker): required when member is true
y (Coaster): never required

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier).
2. Pack items based on the inclusion rules above.
3. Seal the box only when it contains exactly one unit of each required item.
