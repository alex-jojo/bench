---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a (Tea): Required when member is true and (first_order is true or birthday is false)
b (Cookies): Required when birthday is true or (member is true and first_order is true)
c (Birthday card): Required when birthday is true
d (Tasting sample): Required when member is true and birthday is false
e (Decorative ribbon): Required when gift_wrap is true
f (Extra cushioning pad): Required when courier is true
x (Brand sticker): Required when member is true and first_order is true
y (Coaster): Required when gift_wrap is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier)
2. Pack required items based on attribute conditions:
   - Include birthday card (c) if birthday is true
   - Include cookies (b) if birthday is true or (member and first_order are true)
   - Include tea (a) if member is true and (first_order is true or birthday is false)
   - Include tasting sample (d) if member is true and birthday is false
   - Include ribbon (e) if gift_wrap is true
   - Include cushioning (f) if courier is true
   - Include brand sticker (x) if member and first_order are true
   - Include coaster (y) if gift_wrap is true
3. Seal box only when all required items are packed exactly once
