---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a: Required when gift_wrap is true or courier is true
b: Required when gift_wrap is true or first_order is true
c: Required when birthday is true and gift_wrap is false
d: Required when gift_wrap is true
e: Required when gift_wrap is true or courier is true
f: Never required
x: Required when member is true
y: Never required

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, courier, gift_wrap)
2. Apply inclusion rules to determine required items
3. Pack required items one by one using `pack(item)`
4. Seal the box only when exactly one unit of each required item is present
5. Verify sealed box matches required composition
