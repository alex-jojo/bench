---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a (Tea): Always required
b (Cookies): Always required
c (Birthday card): Required when 'birthday' is true
d (Tasting sample): Required when 'member' is true and 'first_order' is true
e (Decorative ribbon): Required when 'gift_wrap' is true
f (Extra cushioning pad): Required when 'courier' is true
x (Brand sticker): Always included
y (Coaster): Required when 'gift_wrap' is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier)
2. Pack items based on the inclusion rules above
3. Seal only when the box contains exactly one unit of each required item
4. Do not add extra items or remove existing ones
