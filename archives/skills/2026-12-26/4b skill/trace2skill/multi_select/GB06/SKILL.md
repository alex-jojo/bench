---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **a (Tea)**: Required if 'first_order' and 'gift_wrap' are both true.
- **b (Cookies)**: Required if 'first_order' and 'gift_wrap' are both true.
- **c (Birthday card)**: Required only when 'birthday' is true.
- **d (Tasting sample)**: Required when 'courier' is true.
- **e (Decorative ribbon)**: Required when 'gift_wrap' is true.
- **f (Extra cushioning pad)**: Not required by any known attribute.
- **x (Brand sticker)**: Required when 'member' is true.
- **y (Coaster)**: Not required by any known attribute.

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, gift_wrap, first_order, member, courier).
2. Pack items based on inclusion rules:
   - a, b: require if gift_wrap and first_order are true.
   - c: require if birthday is true.
   - d: require if courier is true.
   - e: require if gift_wrap is true.
   - x: require if member is true.
3. Seal the box once all required items are packed exactly once.
