---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a: Always required
b: Always required
c: Required when 'Birthday occasion' is Yes (birthday is true)
d: Always required
e: Required when 'Gift wrapping' is Yes (gift_wrap is true) or 'courier' is True (courier is true)
f: Required when 'courier' is True (courier is true)
x: Required when 'member' is true or 'courier' is True (courier is true)
y: Never required

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier)
2. Pack items based on the inclusion rules above
3. Seal the box only when it contains exactly one unit of every required item and no extras
