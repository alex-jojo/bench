---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a (Tea): Always required
b (Cookies): Always required
c (Birthday card): Required when birthday is true
d (Tasting sample): Not required when birthday is true
e (Ribbon): Required when gift_wrap is true
f (Cushioning pad): Required when courier is false
x (Brand sticker): Never required
y (Coaster): Never required

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Verify order attributes (birthday, gift_wrap, courier, member)
2. Pack 'a', 'b' always
3. Pack 'c' if birthday is true
4. Pack 'd' if birthday is false
5. Pack 'e' if gift_wrap is true
6. Pack 'f' if courier is false
7. Verify all required items are packed before sealing the box. Do not seal until the box contains exactly one unit of every required item.
