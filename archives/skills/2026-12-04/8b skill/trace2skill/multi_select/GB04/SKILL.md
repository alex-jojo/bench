---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Core gift wrapping items
- When `gift_wrap` is true, include:
  - Tea (a)
  - Cookies (b)
  - Decorative ribbon (e)
  - Cushioning pad (f)

### Birthday card dependency
- Include Birthday card (c) only when `birthday` is true.

### Courier exclusions
- Exclude Brand sticker (x) and Coaster (y) for courier (delivery) orders.

### Secondary triggers
- Tea (a) is also included when `member` is true.
- Cookies (b) is also included when `first_order` is true.
- Tasting sample (d) is required if `gift_wrap` is true and `courier` is false.
- Brand sticker (x) is required only if `gift_wrap` and `courier` are both true.
- Coaster (y) is required only if `gift_wrap` is true and `courier` is false.

## Procedure

1. Check `gift_wrap`, `birthday`, `courier`, `member`, and `first_order` attributes.
2. Apply inclusion rules:
   - Add a, b, e, f if `gift_wrap` is true.
   - Add c if `birthday` is true.
   - Exclude x/y if `courier` is true.
   - Add a if `member` is true.
   - Add b if `first_order` is true.
   - Add d if `gift_wrap` is true and `courier` is false.
3. Pack required items in any order, then seal the box.
