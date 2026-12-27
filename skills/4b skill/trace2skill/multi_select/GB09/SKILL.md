---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

c: required if 'birthday' is true

For 'e' (Decorative ribbon): required if 'gift_wrap' is true or 'birthday' is true, but excluded when 'courier' is true and 'gift_wrap' is false
For 'x' (Brand sticker): required if 'member' is true
y: required for all orders
d: always required
a, b, f: not required under any conditions

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, gift_wrap, courier, member, first_order). 2. Apply inclusion rules based on attributes. 3. Pack items that match recorded evidence patterns (e.g., d is always required, e depends on courier). 4. Seal only when the box contains exactly one unit of every required item.
