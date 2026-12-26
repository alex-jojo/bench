---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Unified inclusion conditions
- **a (Tea)**: Required when `gift_wrap` is true or `first_order` is true.
- **b (Cookies)**: Required when `gift_wrap` is true or `first_order` is true.
- **c (Birthday card)**: Required only when `birthday` is true (regardless of other attributes).
- **d (Tasting sample)**: Required when `gift_wrap` is true or `member` and `birthday` are both true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true and `first_order` is true.
- **x (Brand sticker)**: Required only if `member` is true or `courier` is true, **but never included when `gift_wrap` is true**.
- **y (Coaster)**: Required when `member` is true and `first_order` is true.

## Procedure

1. Check order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, and `courier`.
2. If `gift_wrap` is true → include a, b, e, f.
3. If `birthday` is true → include c.
4. If `first_order` is true → include a, b.
5. If `courier` is true and `first_order` is true → include f.
6. If `member` and `birthday` are both true → include d.
7. If `member` is true or `courier` is true → include x (but exclude when `gift_wrap` is true).
8. If `member` and `first_order` are both true → include y.
9. Verify quantities match exactly one unit per required item before sealing.
