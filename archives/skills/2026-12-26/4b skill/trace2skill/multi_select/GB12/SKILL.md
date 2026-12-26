---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

For 'c' (Birthday card): include if 'Birthday occasion' is Yes (birthday is true).
For 'e' (Decorative ribbon): include if 'Gift wrapping' is Yes (gift_wrap is true).
For 'b' (Cookies): include if 'first_order' is true.
For 'a' (Tea): include if 'gift_wrap' is true.
For 'f' (Extra cushioning pad): not required unless specified.
For 'x' (Brand sticker): not required unless specified.
For 'y' (Coaster): not required unless specified.
For 'd' (Tasting sample): include if 'courier' is true.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes: birthday, gift_wrap, courier, first_order, member.
2. Pack items based on the above rules.
3. Seal the box only when it contains exactly one unit of every required item.
