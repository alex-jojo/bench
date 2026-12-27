---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Specific conditions
- **Item c (Birthday card)**: Required only when birthday is true
- **Item e (Decorative ribbon)**: Required when gift_wrap is true
- **Item a (Tea)**: Always required
- **Item b (Cookies)**: Always required
- **Item d (Tasting sample)**: Always required
- **Item f (Extra cushioning pad)**: Required when first_order is true
- **Item x (Brand sticker)**: Required when first_order is true or courier is true, but not when member is true and first_order is true
- **Item y (Coaster)**: Required when courier is true or gift_wrap is true

## Procedure

Read the order, choose the required shelf items, pack them and seal the box.

1. Check order attributes (birthday, member, first_order, gift_wrap, courier).
2. Pack items based on the following rules:
   - Birthday card (c) when birthday is true.
   - Ribbon (e) when gift_wrap is true.
   - Tea (a), Cookies (b), and Tasting sample (d) are always required.
   - Extra cushioning pad (f) when first_order is true.
   - Brand sticker (x) when first_order is true or courier is true (but not when member and first_order are true).
   - Coaster (y) when courier is true or gift_wrap is true.
3. Seal only when all required items are packed once.
