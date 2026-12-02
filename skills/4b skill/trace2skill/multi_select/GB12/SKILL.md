---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a (Tea): required when 'gift_wrap' is true
- b (Cookies): required when 'first_order' is true
- c (Birthday card): required when 'birthday' is true
- d (Tasting sample): required when 'gift_wrap' is true
- e (Decorative ribbon): required when 'courier' is true
- f (Extra cushioning pad): required when 'courier' is true
- x (Brand sticker): required when 'member' is true
- y (Coaster): required when 'gift_wrap' is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier).
2. Apply item inclusion rules based on attribute combinations (e.g., birthday + gift_wrap, courier delivery).
3. Pack exactly one unit of each required item using `pack(item)`.
4. Seal the box only when it contains exactly one unit of every required item and no others.
