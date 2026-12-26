---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Shelf item conditions
- **a (Tea)**: Required when `gift_wrap` is true (overrides `member` condition)
- **b (Cookies)**: Required when `gift_wrap` is true or `first_order` is true
- **c (Birthday card)**: Required only when `birthday` and `gift_wrap` are both true
- **d (Tasting sample)**: Required when `first_order` is true or (`gift_wrap` and `birthday` are both true)
- **e (Decorative ribbon)**: Required only when `gift_wrap` is true
- **f (Extra cushioning pad)**: Not required when both `birthday` and `gift_wrap` are true
- **x (Brand sticker)**: Required if `courier` is true
- **y (Coaster)**: Required only when `gift_wrap` is true

## Procedure

1. Verify `birthday`, `gift_wrap`, `first_order`, `courier`, and `member` attributes first. Items dependent on `gift_wrap` (e, y, c, f) are conditional on this.
2. Always include Tea (a) and Brand sticker (x) if applicable.
3. Include Cookies (b) if `gift_wrap` or `first_order` is true.
4. Include Birthday card (c) only if `birthday` and `gift_wrap` are both true.
5. Include Tasting sample (d) if `first_order` is true or if `gift_wrap` and `birthday` are both true.
6. Exclude Extra cushioning pad (f) if both `birthday` and `gift_wrap` are true.
7. Pack required items in any order, ensuring no extras.
8. Seal only when the box contains exactly one unit of each required item and no additional units.
