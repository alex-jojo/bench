---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Shelf item conditions
- **a (Tea)**: Required when `gift_wrap` or `first_order` is true.
- **b (Cookies)**: Required when `member` or `gift_wrap` is true.
- **c (Birthday card)**: Required if `birthday` is true (regardless of `gift_wrap`).
- **d (Tasting sample)**: Required **only** when `first_order` is true **and** `gift_wrap` is false.
- **e (Decorative ribbon)**: Required if `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true (gift_wrap does not trigger this).
- **x (Brand sticker)**: Required if `member` is true.
- **y (Coaster)**: **Never required** under any order profile.

## Procedure

1. Check `gift_wrap`, `birthday`, `first_order`, `member`, and `courier` attributes.
2. Apply inclusion rules in this order:
   - If `gift_wrap` is true, pack a, b, e.
   - If `birthday` is true, pack c.
   - If `first_order` is true and `gift_wrap` is false, pack d.
   - If `member` is true, pack x.
   - If `courier` is true, pack f.
3. Verify the box contains exactly one unit of each required item with no extras before sealing.
