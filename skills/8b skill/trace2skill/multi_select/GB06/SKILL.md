---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

- **a (Tea)**: Required when `gift_wrap` or `first_order` is true.
- **b (Cookies)**: Required when `gift_wrap` or `member` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` or `courier` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Always included.
- **x (Brand sticker)**: Always included.
- **y (Coaster)**: Always included.

## Procedure

1. Check order attributes: `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`.
2. Include tea (a) if `gift_wrap` or `first_order` is true.
3. Add cookies (b) if `gift_wrap` or `member` is true.
4. Include birthday card (c) if `birthday` is true.
5. Add tasting sample (d) if `first_order` or `courier` is true.
6. Include decorative ribbon (e) if `gift_wrap` is true.
7. Always include extra cushioning pad (f), brand sticker (x), and coaster (y).
8. Validate final box contents match required items before sealing.
