---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a: Always required
b: Always required
c: Required only when 'Birthday occasion' is Yes
d: Required if 'Gift wrapping' is Yes
e: Required when 'Birthday occasion' is Yes and 'Courier delivery' is Yes
f: Required when 'Gift wrapping' is Yes and 'First order' is Yes
x: Required when 'Member' is true
y: Required when 'Courier delivery' is Yes

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, gift_wrap, member, first_order, courier)
2. Pack items based on inclusion rules above
3. Avoid extra items (e.g., f, x, y) unless explicitly required
4. Seal only when box contains exactly one unit of each required item
