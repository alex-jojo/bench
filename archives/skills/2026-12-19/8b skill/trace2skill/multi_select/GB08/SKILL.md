---
name: gift-packing
description: Pack and seal an order under the current store's policy.
---
# Gift packing

## Item inclusion rules

Use the recorded evidence for this store.

### Conditional requirements
- **c (Birthday card)**: Required when `birthday` is true **and** `gift_wrap` is false.
- **e (Decorative ribbon)** and **d (Tasting sample)**: Required when `gift_wrap` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.
- **x (Brand sticker)**: Required when `gift_wrap`, `member`, or `first_order` is true.
- **y (Coaster)**: Required only when `courier` is true.
- **a (Tea)** and **b (Cookies)**: Required when `gift_wrap`, `member`, or `first_order` is true.

### Priority rules
- Gift wrapping (`gift_wrap`) overrides birthday card inclusion.
- First order and member status conditions apply independently unless explicitly conflicting.

## Procedure

1. Check `gift_wrap` status first: include a, b, e, d, x, y if true.
2. If `gift_wrap` is false and `birthday` is true, add c last.
3. Include f (Extra cushioning pad) for courier delivery.
4. Add a, b, x if `first_order` or `member` is true.
5. Pack items in any order, then seal the box only after validating all required items are included and no extras exist.
