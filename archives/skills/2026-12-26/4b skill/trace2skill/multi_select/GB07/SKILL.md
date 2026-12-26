---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a (Tea): Always required.
b (Cookies): Always required.
c (Birthday card): Required only if birthday is true.
d (Tasting sample): Required only if courier is true.
e (Decorative ribbon): Required only if gift_wrap is true.
f (Extra cushioning pad): Required only if courier is true.
x (Brand sticker): Required only if member is true and courier is true.
y (Coaster): Required only if courier is true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: member, birthday, courier, gift_wrap
2. Pack items based on the inclusion rules above
3. Seal the box only when it contains exactly one unit of every required item
