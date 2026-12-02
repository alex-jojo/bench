---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- If birthday is true, include "Birthday card" (c)
- If gift_wrap is true, include "Decorative ribbon" (e) and "Extra cushioning pad" (f)
- If courier is true, include "Extra cushioning pad" (f) and "Coaster" (y)
- If member is true, include "Brand sticker" (x)
- If first_order is true, include "Tea" (a) and "Tasting sample" (d)
- Items not listed are excluded regardless of other attributes

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, gift_wrap, courier, member, first_order)
2. Pack items based on the inclusion rules above
3. Seal the box only when it contains exactly one unit of every required item, no more, no less
