---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

a: Always required
b: Always required
c: Required if 'Birthday occasion' is true
d: Never required
e: Required if 'Courier delivery' is true or 'Gift wrapping' is true
f: Required if 'Gift wrapping' is true
x: Never required
y: Never required

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier).
2. Pack tea (a) and cookies (b) unconditionally.
3. Add birthday card (c) if birthday is true.
4. Add ribbon (e) if courier is true or gift_wrap is true.
5. Add cushioning (f) if gift_wrap is true.
6. Seal box with `seal()` when exactly one unit of each required item is present.
