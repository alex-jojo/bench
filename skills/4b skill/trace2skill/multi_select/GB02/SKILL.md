---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

c (Birthday card): required when 'birthday' is true
a (Tea): always required
b (Cookies): always required
d (Tasting sample): never required
e (Decorative ribbon): required when 'gift_wrap' is true
f (Extra cushioning pad): required when 'first_order' and 'gift_wrap' are both true
x (Brand sticker): never required
y (Coaster): required when 'courier' is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Read the order slip and note the attributes: birthday, member, first_order, gift_wrap, courier.
2. Pack items based on their inclusion rules.
3. Sealing may only occur when the box contains exactly one unit of every required item and no others.
