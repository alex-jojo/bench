---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a: Required for all orders
b: Required for all orders
c: Required when birthday is true
d: Required when courier is false
e: Required when gift_wrap is true or courier is true
f: Required when courier is true
x: Required when member is true or courier is true
y: Required when gift_wrap is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

Check order attributes: if gift_wrap is true, pack wrapping items (y/x). If birthday is true, pack birthday card (c). Avoid unneeded items like tasting sample (d) when gift_wrap is true. Verify all conditions before packing to ensure accuracy.
