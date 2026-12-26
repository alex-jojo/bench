---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a: Required if courier is true, birthday is true, gift_wrap and first_order are true, or member and first_order are true.
b: Required if courier is true, birthday is true, gift_wrap and first_order are true, or member and first_order are true.
c: Required if birthday is true
d: Required if birthday and gift_wrap are true
e: Required if gift_wrap is true
f: Required if courier is true, gift_wrap is true, or first_order is true
x: Not required
y: Never required

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply item inclusion rules based on attribute combinations
3. Pack required items one by one
4. Seal the box only when it contains exactly one unit of each required item
5. First pack of each required item earns reward
